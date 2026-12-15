from CLI.menu import (
    register_sacco,
    view_saccos,
    register_vehicle,
    view_vehicles
)
import os
from persistence.json_storage import load_data, save_data
from CLI.menu import register_remittance, view_remittances
from CLI.menu import register_expense, view_expenses


#load all saved data
data = load_data()

while True:
    os.system("clear")
    print("\n--- SACCOTRACK MANAGEMENT SYSTEM ---")
    print("1. Register SACCO")
    print("2. View SACCOs")
    print("3. Register Vehicle")
    print("4. View Vehicles")
    print("5. Record remittance")
    print("6. View remittances")
    print("7. Register expenses")
    print("8. View expenses")
    print("9. Exit")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        register_sacco(data)

    elif choice == "2":
        os.system("clear")
        view_saccos(data["saccos"])
        input("\nPress Enter to return to menu...")

    elif choice == "3":
        register_vehicle(data)

    elif choice == "4":
        os.system("clear")
        view_vehicles(data["saccos"])
        input("\nPress Enter to return to menu...")

    

    elif choice == "5":
        os.system("clear")
        register_remittance(data)
        input("\nPress Enter to return to menu...")

    
    elif choice == "6":
        os.system("clear")
        view_remittances(data["remittances"])
        input("\nPress Enter to return to menu...")

    elif choice == "7":
        os.system("clear")
        register_expense(data)
        input("\nPress Enter to return to menu...")

    elif choice == "8":
        os.system("clear")
        view_expenses(data["expenses"])
        input("\nPress Enter to return to menu...")


    elif choice == "9":
        save_data(data)
        print("Thank you for using SaccoTrack.")
        break
    
    else:
        print("Invalid choice. Try again.")
