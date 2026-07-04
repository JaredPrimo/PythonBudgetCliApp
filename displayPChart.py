from term_piechart import Pie
import csv

def display(filename, transaction_type):
    pChartData = []
    
    # Only Displays debit transactions in chart
    if transaction_type == "debit":         
        #Stores every transaction in log 
        with open(filename,"r",encoding="utf-8") as file:
            data = csv.DictReader(file)
            for row in data:
                if row["tag"]  == "debit":
                    pChartData.append(
                            {
                                "name": str(row["indentifier"]), "value": int(row["value"])
                            }
                        )
        
    # Only Displays debit transactions in chart
    if transaction_type == "credit":         
        #Stores every transaction in log 
        with open(filename,"r",encoding="utf-8") as file:
            data = csv.DictReader(file)
            for row in data:
                if row["tag"]  == "credit":
                    pChartData.append(
                            {
                                "name": str(row["indentifier"]), "value": int(row["value"])
                            }
                        )




    #Sets pie chart options
    pie = Pie(
        pChartData,
        radius=5,
        autocolor=True,
        autocolor_pastel_factor=0,
        legend={"line": 0, "format": "{label} {name:<8} {percent:>5.2f}% [${value}]"},
    )
    #display pie chart
    print(pie)


    #fancy editing stuff i am gonna ignore for right now
    #for data in pChartData:
    #    pie.update(data)
    #    print((Pie(pChartData[0], radius=3, fill="♡")))   


