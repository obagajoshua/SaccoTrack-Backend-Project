from CLI.menu import register_sacco, view_saccos, register_vehicle, view_vehicles
from persistence.json_storage import load_data, save_data


data = load_data() # loads saved saccos
saccos = data["saccos"]
remittances = data["remittances"]
expenses = data["expenses"]
failure_types = data["failure_types"]
maintenance_records = data["maintenance_records"]

while True:
    print("\n---SACCOTRACK MANAGEMENT SYSTEM----")
    print("1. Register SACCO")
    print("2. View SACCOs")
    print("3. Register Vehicle")
    print("4. View Vehicles")
    print("5. Exit")
    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        register_sacco(data)

    elif choice == "2":
        view_saccos(data["saccos"])

    elif choice == "3":
        register_vehicle(saccos)

    elif choice == "4":
        view_vehicles(saccos)

    elif choice == "5":
        save_data(data)
        print("Thank you for using SaccoTrack.")
        break

    else:
        print("Invalid choice. Try again.")

