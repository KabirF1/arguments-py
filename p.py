def calculatetip(billamount,perc):
    tip= (perc/100)*billamount
    return tip

bill= int(input("enter your bill"))
tipperc= int(input("enter tip percentage"))
tipamount= calculatetip(bill,tipperc)
print("tip amount is",tipamount,)