import PySimpleGUI as sg
import sqlite3
import base64
from datetime import datetime

sg.theme('BluePurple')

#itemCatalogue = {
#    "B08HQ89CHH": {
#        "itemName": "apple",
#        "cost": 1.00,
#        "discount": 0.00
#    },
#    "6970823655210": {
#        "itemName": "onion",
#        "cost": 2.00,
#        "discount": 0.00
#    },
#    "716393009581": {
#        "itemName": "olives",
#        "cost": 3.00,
#        "discount": 0.00
#    }
#}

#3574660536737 Aveeno
#3600541309593 Ambre Solaire sunscreen
#0792850148000

itemList = []
itemListBox = []
con = sqlite3.connect("itemCatalogue.db")

def formatItemList(itemList):
    returnString = ""
    newList = []
    for i in itemList:
        #returnString = returnString + i["itemName"] + "\t" + str(i["cost"]) + "\n"
        #returnString = i[1] + "\t" + str(i[2])
        returnString = standardize(i, 30, 51)
        newList.append(returnString)
    return newList

def standardize(list, truncateLength, boxWidth):
    newline = ""
    itemName = list[1]
    itemPrice = list[2]
    itemPriceString = f"{int(itemPrice)}"
    if len(itemName) < (truncateLength + 1):
        #newline = itemName + "-" * 5 + "-" * (20-len(itemName)) + str(itemPrice) + "\n"
        spaces = boxWidth-(len(itemName) + len(itemPriceString))
        newline = itemName + "." * spaces + itemPriceString + "\n"
    else:
        #newline = itemName[:20] + "-" * 5 + str(itemPrice) + "\n"
        spaces = (boxWidth-truncateLength) - len(itemPriceString)
        newline = itemName[:truncateLength] + "." * spaces + itemPriceString + "\n"
    return newline

def getTotalCost(itemList):
    returnTotal = 0.0
    returnString = "0p"
    for i in itemList:
        #returnTotal = returnTotal + i["cost"]
        returnTotal = returnTotal + i[2]
        returnString = f"{int(returnTotal)}" + "p"
    return returnString

def fetchItemCatalogue(con,id):
    cur = con.cursor()
    res = cur.execute("SELECT * from items where id = ?;", (id,))
    firstResult = res.fetchone()
    #print(firstResult)
    return firstResult

def displayLastItem(itemList):
    #print(itemList[0])
    image = itemList[-1][4]
    return image

def printReceiptHeader(p):
    p.text("*******************************\n")
    p.text("-------------------------------\n")
    p.text("\n")
    p.text("Zizzi's Shop")
    p.text("\n")
    p.text("THANK YOU FOR SHOPPING!")
    p.text("\n")
    p.text("\n")
    p.text("sssssssssssssssssssssssssssssss\n")
    p.text("\n")

#def printReceiptItemList(p, itemList):


todayDate = datetime.now()
#formattedDateString = todayDate.strftime("%A %e %B %Y %I:%M %p")
formattedDateString = todayDate.strftime("%A %e %B %Y")
print(formattedDateString)

layout = [
    [sg.Image(source='./shopname.png', size=(620,120))],
    #[sg.Text(formattedDateString, font='Comic 14', pad=((270,0),0))],
    [sg.Push(), sg.Text(formattedDateString, font='Comic 14')],
    [sg.Text('Barcode:', font='Comic 14'),
     sg.Text(size=(15, 1), key='-OUTPUT-', font='Comic 14')], 
    [sg.Image(key='-OUTPUT4-', size=(180,180))],
    [sg.Input(key='-IN-', font='Comic 14', pad=(0,(5,5)))],
    [sg.Button('Reset', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Exit', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Remove', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Print', font='Comic 14', pad=((10,10),(5,5)))],
    #[sg.Text(size=(30, 10), key='-OUTPUT2-')],
    [sg.Listbox(values=['Items\t\t'], key='-OUTPUT2-', size=(50, 8), font='Courier 14', pad=(0,(5,5)))],
    [sg.Text('Total:', pad=((0,(5,5))), font='Comic 14'),
     sg.Text(size=(15, 1), key='-OUTPUT3-', pad=((0,(5,5))), font='Comic 14')]
]

window = sg.Window('Cashier', layout, finalize=True)
window['-IN-'].bind("<Return>", "_Enter")
listbox = window["-OUTPUT2-"]

while True:
    event, values = window.read()

    if event in (None, 'Exit'):
        break

    if event == '-IN-_Enter':
        itemCopy = fetchItemCatalogue(con,values['-IN-'])
        if itemCopy:
            itemList.append(itemCopy)
            itemListBox = formatItemList(itemList)
            window['-OUTPUT-'].update(values['-IN-'])
            #window['-OUTPUT2-'].update(formatItemList(itemList))
            window['-OUTPUT2-'].update(itemListBox)
            #window['-OUTPUT2-'].update(itemList)
            window['-OUTPUT4-'].update(data=displayLastItem(itemList))
            window['-OUTPUT3-'].update(getTotalCost(itemList))
            window['-IN-'].update("")
        else:
            sg.popup(f"Unknown item")
            window['-IN-'].update("")

        
    if event == 'Reset':
        itemList = []
        itemListBox = []
        print(itemList)
        window['-OUTPUT-'].update("")
        window['-OUTPUT2-'].update("")
        window['-IN-'].update("")
        window['-OUTPUT4-'].update(None)
        window['-OUTPUT3-'].update(getTotalCost(itemList))
    if event == 'Remove':
        text = sg.popup_get_text('What item do you want to remove?')
        if text != None:
            try:
                intermediateList = []
                for f in itemList:
                    intermediateList.append(f[0])
                print(intermediateList)
                index = intermediateList.index(text)
                print(index)
                itemList.pop(index)
                #itemListBox.pop(index)
                itemListBox = formatItemList(itemList)
                window['-OUTPUT2-'].update(itemListBox)
                window['-OUTPUT3-'].update(getTotalCost(itemList))
            except Exception as e:
                sg.popup(f"Not in scanned items. Error: {e}")

con.close()
window.close()