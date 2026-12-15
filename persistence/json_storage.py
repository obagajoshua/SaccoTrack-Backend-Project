import json
from sacco import Sacco


def save_data(saccos):
    data = {
        "saccos": []
    }

    for sacco in saccos:
        sacco_data = {
            "name": sacco.name,
            "registration_number": sacco.registration_number
        }

        data["saccos"].append(sacco_data)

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

    return saccos