import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("expenses.json")

def load_expenses() -> list[dict]:
    """Load saved expenses Form json file ,or return an empty list."""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r",encoding="utf-8") as file:
        return json.load(file)
    
def save_expenses(expenses:list[dict]) -> None:
    """Write the list of expense dictionaries back to the JSON file."""
    with DATA_FILE.open("w",encoding="utf-8") as file:
        json.dump(expenses,file,indent=2)    

def add_expenses(expenses : list[dict], amount :float,category : str) -> None:
    """Create a new expense dictionary and persist it."""
    entry ={
        "date": datetime.now().strftime("%Y-%m-%d"),
        "amount" :amount,
        "category" : category.lower(),
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Saved :₹{amount:.2f} under '{entry['category']}'")


def show_summary(expenses : list[dict]) -> None :
    """Calculate and print total spending of current month."""  
    current_month = datetime.now().strftime("%Y-%m")  
    total_by_category : dict[str, float] = {}
    monthly_total = 0.0

    for entry in expenses:
        if entry['date'].startswith(current_month):
            cat = entry["category"]
            amt = entry["amount"]
            total_by_category[cat] = total_by_category.get(cat,0.0) + amt
            monthly_total += amt 
    if monthly_total == 0 :
        print(f"No expenses recorder yet for {current_month} yet . ")
        return 
       
    print(f"\n --- Summary for {current_month}. ---")
    for cat,total in total_by_category.items():
        print(f"{cat.title():<15} ₹{total:.2f}")
    print("-" * 26)       
    print(f"{'Total':<15} ₹{monthly_total:.2f}\n")

def main() -> None :
    expenses = load_expenses()
    print("Expense Tracker Ready !,Command : 'add <amount> <category>','summary,'quit'")

    while True :
        user_input = input("> ").strip()
        if not user_input:
            continue
        parts = user_input.split(maxsplit = 2)
        command = parts[0].lower()

        if command == "add":
            if len(parts) < 3:
                print("Usage: add <amount> <category> (e.g.,add 250 food)")
                continue
            try:
                amount = float(parts[1])
            except ValueError:
                print("Amount must be Number .")
                continue
            add_expenses(expenses , amount ,parts[2])    

        elif command == "summary":
            show_summary(expenses)    

        elif command in ("quit","exit") :
            print("Bye!")
            break 

        else :
            print("Unknown command. Try: add 250 food | summary | quit")    

if __name__ == "__main__":
    main()
