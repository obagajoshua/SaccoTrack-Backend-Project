import json

from sacco import Sacco
from vehicle import Vehicle
from remittance import Remittance
from expense import Expense
from failure_type import FailureType
from maintenance_record import MaintenanceRecord


def save_data(data):

    saved_data = {
        "saccos": [],
        "vehicles": [],
        "remittances": [],
        "expenses": [],
        "failure_types": [],
        "maintenance_records": []
    }

    # Save SACCOs
    for sacco in data["saccos"]:
        saved_data["saccos"].append({
            "name": sacco.name,
            "registration_number": sacco.registration_number
        })

        # Save vehicles belonging to each SACCO
        for vehicle in sacco.vehicles:
            saved_data["vehicles"].append({
                "registration": vehicle.registration,
                "model": vehicle.model,
                "sacco_registration": sacco.registration_number
            })

    # Save remittances
    for record in data["remittances"]:
        saved_data["remittances"].append({
            "date": record.date,
            "amount": record.amount,
            "description": record.description,
            "expected_amount": record.expected_amount,
            "vehicle_registration": record.vehicle.registration
        })

    # Save expenses
    for expense in data["expenses"]:
        saved_data["expenses"].append({
            "date": expense.date,
            "amount": expense.amount,
            "description": expense.description,
            "category": expense.category,
            "payment_method": expense.payment_method
        })

    # Save failure types
    for failure in data["failure_types"]:
        saved_data["failure_types"].append({
            "name": failure.name,
            "description": failure.description
        })

    # Save maintenance records
    for record in data["maintenance_records"]:
        saved_data["maintenance_records"].append({
            "vehicle_registration": record.vehicle.registration,
            "failure_type": record.failure_type.name,
            "date": record.date,
            "cost": record.cost,
            "description": record.description
        })

    with open("data/saccotrack.json", "w") as file:
        json.dump(saved_data, file, indent=4)


def load_data():

    try:
        with open("data/saccotrack.json", "r") as file:
            saved_data = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "saccos": [],
            "remittances": [],
            "expenses": [],
            "failure_types": [],
            "maintenance_records": []
        }

    data = {
        "saccos": [],
        "remittances": [],
        "expenses": [],
        "failure_types": [],
        "maintenance_records": []
    }

    
    for item in saved_data.get("saccos", []):
        sacco = Sacco(item["name"], item["registration_number"])
        data["saccos"].append(sacco)

    # Rebuild vehicles and reconnect them to SACCOs
    vehicles = {}

    for item in saved_data.get("vehicles", []):
        vehicle = Vehicle(item["registration"], item["model"], None)

        for sacco in data["saccos"]:
            if sacco.registration_number == item["sacco_registration"]:
                sacco.add_vehicle(vehicle)
                break

        vehicles[vehicle.registration] = vehicle

    # Rebuild failure types
    failures = {}

    for item in saved_data.get("failure_types", []):
        failure = FailureType(item["name"], item["description"])
        data["failure_types"].append(failure)
        failures[failure.name] = failure

    # Rebuild remittances
    for item in saved_data.get("remittances", []):
        vehicle = vehicles[item["vehicle_registration"]]

        remittance = Remittance(
            item["date"],
            item["amount"],
            item["description"],
            item["expected_amount"],
            vehicle
        )

        data["remittances"].append(remittance)

    # Rebuild expenses
    for item in saved_data.get("expenses", []):
        expense = Expense(
            item["date"],
            item["amount"],
            item["description"],
            item["category"],
            item["payment_method"]
        )

        data["expenses"].append(expense)

    # Rebuild maintenance records
    for item in saved_data.get("maintenance_records", []):
        vehicle = vehicles[item["vehicle_registration"]]
        failure = failures[item["failure_type"]]

        record = MaintenanceRecord(
            vehicle,
            failure,
            item["date"],
            item["cost"],
            item["description"]
        )

        data["maintenance_records"].append(record)

    return data
