import json
with open("expenses.json", "r") as file:
        data = json.load(file)
# Add Expenses
def add_expense(user_date,user_category,user_amount):
    new_expense =  {
        "date" : user_date,
        "category" : user_category,
        "amount" : int(user_amount)
    }
    with open("expenses.json", "r") as file:
        expense = json.load(file)
        expense.append(new_expense)
    with open("expenses.json", "w") as file:
        json.dump(expense,file,indent = 3)
        print("New Item Added Successfully")

# View Expenses   
def view_expense():
    for expense in data:
            print(f"Date: {expense['date']}")
            print(f"Category: {expense['category']}")
            print(f"Amount: {expense['amount']}")
            print("-" * 20)
            print()

#search Expense By Date
def search_by_date():
    user_date = input("Enter Date")
    try:
      for expense in data:
         if expense['date'].lower() == user_date.lower():
            print(f"Date: {expense['date']}")
            print(f"Category: {expense['category']}")
            print(f"Amount: {expense['amount']}")
    except:
        print("Please enter correct date")
              
#Search Expenses By Category   
def search_by_category():
    name = input("Enter Category: ")
    
    for expense in data:
            if expense['category'].lower() == name.lower():
               print(f"Date: {expense['date']}")
               print(f"Category: {expense['category']}")
               print(f"Amount: {expense['amount']}")
           
# Update Expenses with New Amount  
def update_expense():
    user_category = input("Enter Category name: ")
    user_amount = int(input("Enter Amount: "))
    
    for expense in data:
         if expense['category'].lower() == user_category.lower():
            expense["amount"] += user_amount
            print("Amount Added Successflly")
    with open("expenses.json", "w") as file:
          json.dump(data, file, indent = 3)
    
# Delete Expenses 
def delete_expense():
     name = input("Enter Category")
     i = 0
     for expense in data:
            if expense['category'].lower() == name.lower():
                 data.remove(expense)
                 print(f"Item {name} was successfully Deleted")
                 
     with open("expenses.json", "w") as file:
          json.dump(data, file, indent = 3)

                 


              




