import expense_manager
import reports
while True:
  print("1️⃣  Add Expenses")
  print("2️⃣  View Expenses")
  print("3️⃣  Search by date")
  print("4️⃣  search by category")
  print("5️⃣  Update Expenses")
  print("6️⃣  Delete Expenses")
  print("7️⃣  Monthly Report")
  print("8️⃣  Calculate Total")
  print("9️⃣  Show Report")
  print("🔟  Exit")
  option = int(input("Enter you choice"))

  match option:
      case 1:
        add1 = input("Enter date")
        add2 = input("Enter Category")
        add3 = input("Enter Amount")
        expense_manager.add_expense(add1,add2,add3)
       
      case 2:
        expense_manager.view_expense()
      case 3:
        expense_manager.search_by_date()
      case 4:
        expense_manager.search_by_category()
      case 5:
        expense_manager.update_expense()
      case 6:
        expense_manager.delete_expense()
      case 7:
        reports.monthly_expense()
      case 8:
        reports.calculate_total()
      case 9:
        reports.category_report()
      case 10:
        print("exiting........")
        break
      case _:
        print("default")

       
