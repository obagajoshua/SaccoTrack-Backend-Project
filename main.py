from CLI.menu import register_sacco, view_saccos
from persistence.json_storage import load_data, save_data


# Load existing SACCOs
saccos = load_data()


while True:
    print("\n---SACOTRACK MANAGEMENT SYSTEM---")
    print("1. Register SACCO")
    print("2. View SACCOs")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        register_sacco(saccos)

    elif choice == "2":
        view_saccos(saccos)

    elif choice == "3":
        save_data(saccos)
        print("Thank you for using SaccoTrack.")
        break

    else:
        print("Invalid choice. Try again.")