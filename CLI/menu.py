from sacco import Sacco
from persistence.json_storage import save_data
from vehicle import Vehicle
from remittance import Remittance
from persistence.json_storage import save_data


def register_sacco(data):
    print("\n--- SACCO REGISTRATION ---")

    name = input("Enter SACCO name: ").strip()
    registration_number = input("Enter SACCO registration number: ").strip()

    if not name or not registration_number:
        print("All fields are required.")
        return

    for sacco in data["saccos"]:
        if sacco.registration_number == registration_number:
            print("This SACCO is already registered.")
            return

    new_sacco = Sacco(name, registration_number)
    data["saccos"].append(new_sacco)

    save_data(data)
    print("SACCO registered successfully!")


def view_saccos(saccos):
    print("\n--- REGISTERED SACCOS ---")

    if not saccos:
        print("No SACCOs registered yet.")
        return

    for sacco in saccos:
        print("------------------------")
        print(f"SACCO Name: {sacco.name}")
        print(f"Registration Number: {sacco.registration_number}")
        print(f"Number of Vehicles: {len(sacco.vehicles)}")

def register_vehicle(saccos):
    print("\n--- VEHICLE REGISTRATION ---")

    if not saccos:
        print("Register a SACCO first.")
        return

    registration = input("Enter vehicle registration: ").strip()
    model = input("Enter vehicle model: ").strip()

    if not registration or not model:
        print("All fields are required.")
        return

    # Check whether the registration already exists
    for sacco in saccos:
        for vehicle in sacco.vehicles:
            if vehicle.registration.upper() == registration.upper():
                print("This vehicle is already registered.")
                return

    print("\nAvailable SACCOs:")

    for index, sacco in enumerate(saccos, start=1):
        print(f"{index}. {sacco.name}")

    try:
        choice = int(input("Choose SACCO number: "))

        if choice < 1 or choice > len(saccos):
            print("Invalid SACCO selection.")
            return

        selected_sacco = saccos[choice - 1]

        new_vehicle = Vehicle(registration, model, None)

        selected_sacco.add_vehicle(new_vehicle)

        save_data(saccos)

        print("Vehicle registered successfully!")

    except ValueError as error:
        print(f"Invalid input: {error}")


def view_vehicles(saccos):
    print("\n--- REGISTERED VEHICLES ---")

    found = False

    for sacco in saccos:
        for vehicle in sacco.vehicles:
            found = True
            print("------------------------")
            print(f"Registration: {vehicle.registration}")
            print(f"Model: {vehicle.model}")
            print(f"SACCO: {sacco.name}")

    if not found:
        print("No vehicles registered yet.")


