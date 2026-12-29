from escpos.printer import Usb

def standardize(list):
    newline = ""
    itemName = list[0]
    itemPrice = list[1]
    itemPriceString = f"{int(itemPrice)}"
    if len(itemName) < 21:
        #newline = itemName + "-" * 5 + "-" * (20-len(itemName)) + str(itemPrice) + "\n"
        spaces = 31-(len(itemName) + len(itemPriceString))
        newline = itemName + "." * spaces + itemPriceString + "\n"
    else:
        #newline = itemName[:20] + "-" * 5 + str(itemPrice) + "\n"
        spaces = 11 - len(itemPriceString)
        newline = itemName[:20] + "." * spaces + itemPriceString + "\n"
    return newline

items = [["Green Olives", 5.0], ["Multi-seeded Ryvita Thins", 8.99], ["Jacobs Cream Crackers Double Pack", 18.99]]

#""" Obtained input and output usb from: https://github.com/id0Sch/printy/blob/main/backend/backend/printer.py"""
p = Usb(0x0483, 0x5840, {}, 0, 0x82, 0x4)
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
for i in items:
    p.text(standardize(i))

#p.image("shopname.png")
#p.barcode('4006381333931', 'EAN13', 64, 2, '', '')
#p.cut()