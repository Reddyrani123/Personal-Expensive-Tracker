import json
with open("expenses.json", "r") as file:
        data = json.load(file)
# View monthly Report 
def monthly_expense():
    month = input("Enter Month(YYYY-MM): ")
    total = 0
    for expense in data:
         if expense["date"].startswith(month):
              total += int(expense["amount"])
    print(f"Total expenses for {month} : {total}")

# Calculating Total Expenses    
def calculate_total():
    total = 0
    for expense in data:
        total += int(expense['amount'])
    print(f"Total Amount: {total}")

# Veiw Reports Based On Category    
def category_report():
    user_category = input("Enter category: ")
    total = 0
    for expense in data:
         if expense['category'].lower() == user_category.lower():
              print(f"Date : {expense['date']} Amount : {expense["amount"]}")
              total += expense['amount']
    print(f"Total: {total}")
               
