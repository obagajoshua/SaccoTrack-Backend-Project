from sacco import Sacco
from persistence.json_storage import save_data
from vehicle import Vehicle
from remittance import Remittance
from persistence.json_storage import save_data
from expense import Expense
from failure_type import FailureType
from maintenance_record import MaintenanceRecord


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

def register_remittance(data):
    vehicles = []

    #collects vehicles from all registered SACCOs
    for sacco in data["saccos"]:
        for vehicle in sacco.vehicles:
            vehicles.append(vehicle)

    if not vehicles:
        print("No vehicles registered. Register a vehicle first.")
        return

    print("\n--- SELECT VEHICLE ---")

    for index, vehicle in enumerate(vehicles, start=1):
        print(f"{index}. {vehicle.registration} - {vehicle.model}")

    try:
        choice = int(input("\nChoose vehicle: "))

        if choice < 1 or choice > len(vehicles):
            print("Invalid vehicle selection.")
            return

        selected_vehicle = vehicles[choice - 1]

        date = input("Enter date (e.g. 2026-12-15): ").strip()
        if not date:
            raise ValueError("Date cannot be empty.")

        expected = float(input("Expected amount: "))
        actual = float(input("Actual amount: "))
        description = input("Description: ").strip()

        if not description:
            raise ValueError("Description cannot be empty.")

        remittance = Remittance(
            date,
            actual,
            description,
            expected,
            selected_vehicle
        )

        data["remittances"].append(remittance)
        save_data(data)

        print("\nRemittance registered successfully.")
        print(f"Shortfall: KSh {remittance.calculate_shortfall():,.2f}")

    except ValueError as error:
        print(f"Invalid input: {error}")


def view_remittances(remittances):
    print("\n--- REGISTERED REMITTANCES ---")

    if not remittances:
        print("No remittances recorded.")
        return

    for remittance in remittances:
        print("------------------------")
        remittance.display_details()

def register_expense(data):
    print("\n--- REGISTER EXPENSE ---")

    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        if not date:
            raise ValueError("Date cannot be empty.")

        amount = float(input("Enter amount: "))

        description = input("Enter description: ").strip()
        category = input("Enter expense category: ").strip()
        payment_method = input("Enter payment method: ").strip()

        if not description:
            raise ValueError("Description cannot be empty.")

        if not category:
            raise ValueError("Category cannot be empty.")

        if not payment_method:
            raise ValueError("Payment method cannot be empty.")

        expense = Expense(
            date,
            amount,
            description,
            category,
            payment_method
        )

        data["expenses"].append(expense)
        save_data(data)

        print("\nExpense registered successfully.")

    except ValueError as error:
        print(f"Invalid input: {error}")


def view_expenses(expenses):
    print("\n--- REGISTERED EXPENSES ---")

    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print("------------------------")
        expense.display_details()

def register_failure_type(data):
    print("\n--- REGISTER FAILURE TYPE ---")

    try:
        name = input("Enter failure type: ").strip()
        description = input("Enter description: ").strip()

        if not name:
            raise ValueError("Failure type cannot be empty.")

        if not description:
            raise ValueError("Description cannot be empty.")

        # Prevent duplicate failure types
        for failure in data["failure_types"]:
            if failure.name.lower() == name.lower():
                raise ValueError("This failure type already exists.")

        failure_type = FailureType(name, description)

        data["failure_types"].append(failure_type)
        save_data(data)

        print("\nFailure type registered successfully.")

    except ValueError as error:
        print(f"Invalid input: {error}")


def view_failure_types(failure_types):
    print("\n--- REGISTERED FAILURE TYPES ---")

    if not failure_types:
        print("No failure types recorded.")
        return

    for failure in failure_types:
        print("------------------------")
        print(f"Failure: {failure.name}")
        print(f"Description: {failure.description}")
        print(f"Maintenance records: {len(failure.maintenance_records)}")


def register_maintenance_record(data):
    print("\n--- REGISTER MAINTENANCE RECORD ---")

    # Collect all registered vehicles
    vehicles = []

    for sacco in data["saccos"]:
        for vehicle in sacco.vehicles:
            vehicles.append(vehicle)

    if not vehicles:
        print("No vehicles registered.")
        return

    if not data["failure_types"]:
        print("No failure types registered. Register a failure type first.")
        return

    # Select vehicle
    print("\n--- SELECT VEHICLE ---")

    for index, vehicle in enumerate(vehicles, start=1):
        print(f"{index}. {vehicle.registration}")

    try:
        vehicle_choice = int(input("\nChoose vehicle: "))

        if vehicle_choice < 1 or vehicle_choice > len(vehicles):
            raise ValueError("Invalid vehicle selection.")

        selected_vehicle = vehicles[vehicle_choice - 1]

        # Select failure type
        print("\n--- SELECT FAILURE TYPE ---")

        for index, failure in enumerate(data["failure_types"], start=1):
            print(f"{index}. {failure.name}")

        failure_choice = int(input("\nChoose failure type: "))

        if failure_choice < 1 or failure_choice > len(data["failure_types"]):
            raise ValueError("Invalid failure type selection.")

        selected_failure = data["failure_types"][failure_choice - 1]

        # Collect maintenance details
        date = input("Enter maintenance date (YYYY-MM-DD): ").strip()
        cost = float(input("Enter maintenance cost: "))
        description = input("Enter description: ").strip()

        if not date:
            raise ValueError("Date cannot be empty.")

        if not description:
            raise ValueError("Description cannot be empty.")

        # Create and connect the maintenance record
        record = MaintenanceRecord(
            selected_vehicle,
            selected_failure,
            date,
            cost,
            description
        )

        data["maintenance_records"].append(record)

        save_data(data)

        print("\nMaintenance record registered successfully.")
        print(f"Vehicle: {selected_vehicle.registration}")
        print(f"Failure: {selected_failure.name}")

    except ValueError as error:
        print(f"Invalid input: {error}")


def view_maintenance_records(records):
    print("\n--- MAINTENANCE RECORDS ---")

    if not records:
        print("No maintenance records found.")
        return

    for record in records:
        print("------------------------")
        record.display_details()