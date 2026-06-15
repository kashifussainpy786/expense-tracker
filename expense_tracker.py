import json
class Expense:
    def __init__(self,description,amount,date):
        self.description = description
        self.amount = amount
        self.date = date
    def __str__(self):
        return(f"description:{self.description}\n"
        f"amount:{self.amount}\n"
        f"date:{self.date}\n")

class ExpenseManager:
    def __init__(self):
        self.expense_store = []
    def add_expense(self,expense):
        self.expense_store.append(expense)
    def view_all_expense(self):
        if not self.expense_store:
            print("NO EXPENSE...")
        else:
            for expense in self.expense_store:
                print(expense)
    def delete_expense(self,description):
        for  expense in self.expense_store:
            if expense.description == description:
                self.expense_store.remove(expense)
                print("EXPENSE HAS BEEN DELETED SUCCESSSFULLY...")
                break
        else:
            print("NO MATCH FOUND...")
    def update_expense(self,description,field_name, new_value):
        for  expense in self.expense_store:
            if expense.description == description:
                setattr(expense,field_name,new_value)
                print("UPDATED SUCCESSFULLY")
                break
        else:
            print("NO MATCH FOUND")
    def search_expense(self,description):
        found = False
        for  expense in self.expense_store:
            if expense.description == description:
                print(expense)
                found = True
                return expense 
        if not found:
            print("NO MATCH FOUND")
    def view_by_category(self,description):
            found = False
            for  expense in self.expense_store:
                if expense.description == description:
                    print(expense)
                    found = True
            if not found:
                print("NO MATCH FOUND")		
    def total_by_category(self,description):
        total = 0
        for  expense in self.expense_store:
            if expense.description == description:
                total += expense.amount
        if total == 0:
            print("NOMATCHFOUND")
        else:
            print(total)
    def total_overall(self):
        total = 0
        for  expense in self.expense_store:
            total += expense.amount
        if total == 0:
            print("NOMATCHFOUND")
        else:
            print(total)
    def save_to_file(self):
        data = []
        for expense in self.expense_store:
            data.append(expense.__dict__)
        with open("expense.json","w")as file:
            json.dump(data,file)
    def load_from_file(self):
        try:
            with open("expense.json","r")as file:
                data = json.load(file)
                for d in data:
                    e = Expense(**d)
                    self.expense_store.append(e)
        except FileNotFoundError:
            print("NO FILE FOUND..")
Manager = ExpenseManager()
Manager.load_from_file()
while True:
    print("__MAIN MENU__")
    print("1-add_expense:")
    print("2-view_all_expense:")
    print("3-delete_expense:")
    print("4-update_expense:")
    print("5-search_expense:")
    print("6-view_by_category:")
    print("7-total_by_category:")
    print("8-total_overall:")
    print("0-exit:")
    choice = int(input("ENTER A NUMBER:"))
    
    if choice == 0:
        print("GOOD BYE...")
        Manager.save_to_file()
        break
    elif choice == 1:
        description = input("ENTER DESCRIPTION:")
        while True:
            try:
                amount = int(input("ENTER AMOUNT:"))
                break
            except ValueError:
                print("AMOUNT CAN NOT BE STRING ")
        date = input("Enter Date:")
        new_expense = Expense(description,amount,date)
        Manager.add_expense(new_expense)
        print("ADDED SUCCESSFULLY")
          
        
    elif choice == 2:
       Manager.view_all_expense()

    elif choice == 3:
        description = input("ENTER DESCRIPTION:")
        Manager.delete_expense(description)

    elif choice == 4:
       description = input("ENTER DESCRIPTION:")
       field_name = input("ENTER FIELD: ")
       new_value = input("ENTER NEW VALUE: ") 
       Manager.update_expense(description,field_name,new_value)

    elif choice == 5:
        description = input("ENTER DESCRIPTION:")
        Manager.search_expense(description)

    elif choice == 6:
        description = input("ENTER DESCRIPTION:")
        Manager.view_by_category(description)

    elif choice == 7:
        description = input("ENTER DESCRIPTION:")
        Manager.total_by_category(description)

    elif choice == 8:
        Manager.total_overall()
