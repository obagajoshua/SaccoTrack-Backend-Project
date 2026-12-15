import json
from sacco import Sacco
from vehicle import Vehicle


def save_data(saccos):
    data = {
        "saccos": [],
        "vehicles": []
    }

    for sacco in saccos:
        data["saccos"].append({
            "name": sacco.name,
            "registration_number": sacco.registration_number
        })

        for vehicle in sacco.vehicles:
            data["vehicles"].append({
                "registration": vehicle.registration,
                "model": vehicle.model,
                "sacco_registration": sacco.registration_number
            })

    with open("data/saccotrack.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    try:
        with open("data/saccotrack.json", "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        return []

    saccos = []

    for sacco_data in data["saccos"]:
        sacco = Sacco(
            sacco_data["name"],
            sacco_data["registration_number"]
        )
        saccos.append(sacco)

    for vehicle_data in data.get("vehicles", []):
        vehicle = Vehicle(
            vehicle_data["registration"],
            vehicle_data["model"],
            None
        )

        for sacco in saccos:
            if sacco.registration_number == vehicle_data["sacco_registration"]:
                sacco.add_vehicle(vehicle)
                break

    return saccos