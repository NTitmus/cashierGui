from escpos.printer import Usb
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
globalDiscountAmount = 5
globalDicountApplied = False

con = sqlite3.connect("itemCatalogue.db")
p = Usb(0x0483, 0x5840, {}, 0, 0x82, 0x4)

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

def getDiscount(itemList):
    returnDiscountAmount = 0.0
    returnString = "0p"
    for i in itemList:
        returnDiscountAmount = returnDiscountAmount + i[2] * globalDiscountAmount / 100
        returnString = f"{int(returnDiscountAmount)}" + "p"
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

#def printReceipt(p, itemList):
#    print("hello")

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
    [sg.Image(key='-OUTPUT4-')],
    [sg.Input(key='-IN-', font='Comic 14', pad=(0,(5,5)))],
    [sg.Button('Reset', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Exit', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Remove', font='Comic 14', pad=((10,10),(5,5))), sg.Button('Print', font='Comic 14', pad=((10,10),(5,5))) ,sg.Button( \
    'help', font='Comic 14', pad=((10,10),(5,5)))], 
    #[sg.Text(size=(30, 10), key='-OUTPUT2-')],
    [sg.Listbox(values=['Items\t\t'], key='-OUTPUT2-', size=(50, 8), font='Courier 14', pad=(0,(5,5)))],
    [sg.Text('Total:', pad=((0,(5,5))), font='Comic 14'),
     sg.Text(size=(14, 1), key='-OUTPUT3-', pad=((0,(5,5))), font='Comic 14')],
    [sg.Text('Discount:', pad=((0,(5,5))), font='Comic 14'),
     sg.Text(size=(14, 1), key='-OUTPUT5-', pad=((0,(5,5))), font='Comic 14')]
]

window = sg.Window('Cashier', layout, finalize=True)
window['-IN-'].bind("<Return>", "_Enter")
listbox = window["-OUTPUT2-"]

while True:
    event, values = window.read()

    if event in (None, 'Exit'):
        break

    if event == '-IN-_Enter':
        if values['-IN-'] == "4006381333931":
            globalDicountApplied = True
            window['-IN-'].update("")
        else:
            itemCopy = fetchItemCatalogue(con,values['-IN-'])
            if itemCopy:
                itemList.append(itemCopy)
                #print(itemList)
                itemListBox = formatItemList(itemList)
                window['-OUTPUT-'].update(values['-IN-'])
                #window['-OUTPUT2-'].update(formatItemList(itemList))
                window['-OUTPUT2-'].update(itemListBox)
                #window['-OUTPUT2-'].update(itemList)
                window['-OUTPUT4-'].update(data=displayLastItem(itemList))
                window['-OUTPUT3-'].update(getTotalCost(itemList))
                if globalDicountApplied:
                    window['-OUTPUT5-'].update(getDiscount(itemList))
                window['-IN-'].update("")
            else:
                sg.popup(f"Unknown item")
                window['-IN-'].update("")

        
    if event == 'Reset':
        itemList = []
        itemListBox = []
        globalDicountApplied = False
        #print(itemList)
        window['-OUTPUT-'].update("")
        window['-OUTPUT2-'].update("")
        window['-IN-'].update("")
        window['-OUTPUT4-'].update(None)
        window['-OUTPUT3-'].update(getTotalCost(itemList))
        window['-OUTPUT5-'].update("")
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
    if event == 'Print':
        printReceiptHeader(p)
        for a in itemList:
            print(type(a))
            print(a[1] + str(a[2]))
            lineToBePrinted = standardize(a, 20, 32)
            p.text(lineToBePrinted)
        
        x = getTotalCost(itemList)
        newX = x[:-1]
        totalString = standardize((None,"TOTAL", newX,None,None), 20, 32)
        p.text("\n")
        p.text(totalString)
        p.text("\n")
        newY = "0"
        if globalDicountApplied:
            y = getDiscount(itemList)
            newY = y[:-1]
            discountString = standardize((None,"Discount", newY,None,None), 20, 32)
            p.text(discountString)
        p.text("\n")
        p.text(standardize((None,"BALANCE DUE",int(newX)-int(newY),None,None), 20, 32))

        p.text("\n")
        p.text("\n")
        p.text("\n")
        p.text("Receive a discount at your next shop!")
        p.barcode('4006381333931', 'EAN13', 64, 2, '', '')
        p.cut()


con.close()
window.close()