#Bruk Budgeting app Basic functionality
import pandas as pd
import plotly.express as px
import datetime, os, cowsay, csv, io, displayPChart

#Basic C8lass for tracking transactions
class transaction:
    tag=""
    indentifier =""
    value = 0
    date = datetime.datetime(1000,1,1)

#Variables
balance= 0 
account = 0
income = []
expenses= []
start = True
userInput=""
cOfDebit = 0
cOfCredit = 0

#Create Log file and data structure
data_struct= "tag,indentifier,value,date"

try:
    with open("transaction_log.csv","r",encoding="utf-8") as file:
        pass
except:
    with open("transaction_log.csv","w",enconding="utf-8") as file:
        file.write(data_struct)


def trackBalance(income,expense):
    balance = 0
    track = 0
    for t in income:
        balance += t.value;
    for t in expense:
        track -= -t.value;
    
    balance = balance - track
    return balance;

def dctrans(expenseArray,transactionType):
    t = transaction()
    if transactionType == "credit":
        t.tag ="credit"
    else:
        t.tag ="debit"
    t.value = int(input(f"Enter Value of {transactionType}:\n"))
    t.indentifier = str(input("Description:\n"))
    t.date =  datetime.datetime.now()
    expenseArray.append(t)

#MAIN 
while start:
    #Clear screen for clarity 
    os.system('cls' if os.name=='nt' else 'clear')
    
    #Title Art
    with open("ascii-art.txt","r") as asciiTitle:
        print(asciiTitle.read()+"\n\n")

    #Basic Instructions
    print("Balance: $",trackBalance(income,expenses))
    print("[x] Add income\n[b] Add expense \n[c] View expenses \n[a] View Income \n[e] END")

    #make changes based on userInput
    userInput = input() 
    
    #Credit
    if userInput == 'x':
        #Store to log
        with open("transaction_log.csv","a", encoding="utf-8") as file:
            #Capture user input and stores to array and log
            dctrans(income,"credit")
            file.write("\n")
            file.write(f"{income[cOfCredit].tag},{income[cOfCredit].indentifier},{income[cOfCredit].value},{income[cOfCredit].date.strftime("%x")}")
            cOfCredit+=1



    #Debit
    elif(userInput == 'b'):
        
        #store to log
        with open("transaction_log.csv","a",encoding="utf-8") as file:
            #capture user value of expense and descrption
            dctrans(expenses,"debit")
            file.write("\n")
            file.write(f"{expenses[cOfDebit].tag},{expenses[cOfDebit].indentifier},{expenses[cOfDebit].value},{expenses[cOfDebit].date.strftime("%x")}")
            cOfDebit+=1

    #Display  debit pie chart:
    elif(userInput == 'c'):
        #store to log
        #df = pd.read_csv("/Users/jbox/Documents/creditDebit/transaction_log.csv")
        #df = pd.read_csv("https://raw.githubusercontent.com/plotly/datasets/master/2014_apple_stock.csv")
        #fig = px.pie(df, values='value', names='indentifier', title= 'Expenses')
        #fig.show()
        displaying = True
        while displaying:
            displayPChart.display("transaction_log.csv","debit")
            print("\n\n Press Enter to Exit....")
            if(input() == "" or input() == "e" ):
                displaying = False

    #Display credit pie chart:
    elif(userInput == 'a'):
        displaying = True
        while displaying:
            displayPChart.display("transaction_log.csv","credit")
            print("\n\n Press Enter to Exit....")
            if(input() == "" or input() == "e" ):
                displaying = False


    #exit
    elif(userInput == 'e' or userInput =='E'):
        file.close()
        cowsay.cow("Bruk budgeting CLOSED")
        start = False
