#Bruk Budgeting app Basic functionality
import pandas as pd
import plotly.express as px
import datetime
import os
import cowsay
import csv 
import io

#Basic C8lass for tracking transactions
class transaction:
    tag=""
    indentifier =""
    value = 0
    date = datetime.datetime(1000,1,1)

#Variables
balance= 0 
account = 0
income = [0]
expenses= []
start = True
userInput=""

#Create Log file and data structure
data_struct= "tag,indentifier,value,date"
#with open("transaction_log.csv","a",encoding="utf-8") as file:
#    file.write(data_struct)

#
def trackBalance(income,expense):
    balance = 0
    track = 0
    for t in income:
        balance += t;
    for t in expense:
        track -= -t.value;
    
    balance = balance - track
    return balance;

def debit(expenseArray):
    t = transaction()
    t.tag ="empty"
    t.value = int(input("Enter Value of Debit:\n"))
    t.indentifier = str(input("Description:\n"))
    t.date =  datetime.datetime.now()
    expenseArray.append(t)

c=0;
while start:
    #Clear screen for clarity 
    #    os.system('cls' if os.name=='nt' else 'clear')
   
    #Basic Instructions
    print("Balance: $",trackBalance(income,expenses))
    print("Add income 'x'\nAdd expense 'b'\nView expenses'c'\n END 'e'")

    #make changes based on userInput
    userInput = input() 
    
    #Credit
    if userInput == 'x':
        userInput = input("Enter income:\n")
        income.append(int(userInput))

    #Debit
    elif(userInput == 'b'):
        
        #store to log
        with open("transaction_log.csv","a",encoding="utf-8") as file:
            #capture user value of expense and descrption
            debit(expenses)
            file.write("\n")
            file.write(f"{expenses[c].tag},{expenses[c].indentifier},{expenses[c].value},{expenses[c].date.strftime("%x")}")
        c+=1
    elif(userInput == 'c'):
        #store to log
        df = pd.read_csv("/Users/jbox/Documents/creditDebit/transaction_log.csv")
        #df = pd.read_csv("https://raw.githubusercontent.com/plotly/datasets/master/2014_apple_stock.csv")
        fig = px.pie(df, values='value', names='indentifier', title= 'Expenses')
        fig.show()

    #exit
    elif(userInput == 'e' or userInput =='E'):
        file.close()
        cowsay.cow("Bruk budgeting CLOSED")
        start = False
