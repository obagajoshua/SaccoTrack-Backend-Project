from sacco import Sacco
from persistence.json_storage import save_data
import os


def register_sacco(saccos):
    os.system("clear")
    print("\n--- SACCO REGISTRATION ---")

    name = input("Enter SACCO name: ").strip()
    registration_number = input("Enter SACCO registration number: ").strip()

    if not name or not registration_number:
        print("All fields are required.")
        return
    
    for sacco in saccos:
        if sacco.registration_number == registration_number:
            print("This SACCO is already registered.")
            return

    new_sacco = Sacco(name, registration_number)

    saccos.append(new_sacco)

    save_data(saccos)

    print("SACCO registered successfully!")


def view_saccos(saccos):
    os.system("clear")
    print("\n--- REGISTERED SACCOs ---")

    if not saccos:
        print("No SACCOs registered yet.")
        return

    for sacco in saccos:
        sacco.display_details()
        print("----------------------")

    input("\nPress Enter to return to menu...")