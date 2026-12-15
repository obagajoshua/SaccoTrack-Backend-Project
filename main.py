from CLI.menu import (
    register_sacco,
    view_saccos,
    register_vehicle,
    view_vehicles
)

from persistence.json_storage import load_data, save_data


saccos = load_data()

while True:
    print("\n===== SACCOTRACK MANAGEMENT SYSTEM =====")
    print("1. Register SACCO")
    print("2. View SACCOs")
    print("3. Register Vehicle")
    print("4. View Vehicles")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        register_sacco(saccos)

    elif choice == "2":
        view_saccos(saccos)

    elif choice == "3":
        register_vehicle(saccos)

    elif choice == "4":
        view_vehicles(saccos)

    elif choice == "5":
        save_data(saccos)
        print("Thank you for using SaccoTrack.")
        break

    else:
        print("Invalid choice. Try again.")
