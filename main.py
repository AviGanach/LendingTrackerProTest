import validation as vld
from storage import storage_menu
from office import office_menu



inventory = [
    {
    "id": 101,
    "name": "Canon EOS Camera",
    "category": "Photography",
    "borrower": None, # Borrower name or None if available
    "due_date": None # datetime.date object or None
    },
    {
    "id": 102,
    "name": "Canon LLT Camera",
    "category": "Photography",
    "borrower": None, # Borrower name or None if available
    "due_date": None
    },
    {
    "id": 103,
    "name": "HP EOS Computer",
    "category": "Computers",
    "borrower": None, # Borrower name or None if available
    "due_date": None # datetime.date object or None
    }
]


                
def main_menu(inventory) -> None:
    while True:
        select = vld.int_validation(input("press:\n1) For storage services.\n2)for office services.\n3)EXIT"))
        if select == 1:
            storage_menu(inventory)
        elif select == 2:
            office_menu(inventory)   
        elif select == 3:
            break 
        else:
            print("Invalid input")   
            

main_menu(inventory)