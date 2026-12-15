from sacco import Sacco
from vehicle import Vehicle
from remittance import Remittance
from expense import Expense
from failure_type import FailureType
from maintenance_record import MaintenanceRecord

       # sacco creation

SuperMetro = Sacco("SuperMetro", "SM#$SACCO")

       # vehicles

vehicle1 = Vehicle("KMJ 123A", "Toyota Hiace", None)
vehicle2 = Vehicle("KMJ 343D", "Nissan Caravan", None)

       # register vehicle under a sacco

SuperMetro.add_vehicle(vehicle1)
SuperMetro.add_vehicle(vehicle2)

        # display sacco info

SuperMetro.display_details()
print("---VEHICLE INFO---")

        # display individual vehicle info

vehicle1.display_details()

       # REMITTANCE INSTANCES

print("---REMITTANCE RECORDS---")

remittance1 = Remittance("2026-12-13", 4000, "Daily vehicle remittance", 5000, vehicle1)

remittance1.display_details()

    #EXPENSE RECORDS INSTANCES

print("---EXPENSE RECORDS---")

expense1 = Expense("2026-12-13", 2500, "Vehicle repair", "Maintenance", "M-pesa")

expense1.display_details()

print("\n---MAINTENANCE RECORDS---")

# Create reusable failure categories
brake_failure = FailureType(
    "Brake Failure",
    "Problems with the vehicle braking system"
)

engine_failure = FailureType(
    "Engine Failure",
    "Problems with the vehicle engine"
)

# Create maintenance incidents
record1 = MaintenanceRecord(
    vehicle1,
    brake_failure,
    "2026-12-14",
    5000,
    "Brake pads replaced"
)

print("---encapsulation test---")
print("Original cost:", record1.cost)
record1.cost = 8000
print("Updated cost:", record1.cost)
record1.cost = 5000
record2 = MaintenanceRecord(
    vehicle2,
    brake_failure,
    "2026-12-14",
    7000,
    "Brake system repaired"
)
print("---Relationships tests")
print("Brake failure incidents:", len(brake_failure.maintenance_records))
print("Vehicle 1 maintenance records:", len(vehicle1.maintenance_records))
print("Vehicle 2 maintenance records:", len(vehicle2.maintenance_records))

record3 = MaintenanceRecord(
    vehicle1,
    engine_failure,
    "2026-12-14",
    12000,
    "Engine oil leak repaired"
)

# Display records
record1.display_details()
print()

record2.display_details()
print()

record3.display_details()

# Check relationships
print("\n===== RELATIONSHIP TESTS =====")

print("Vehicle 1 records:",
      len(vehicle1.maintenance_records))

print("Brake failure incidents:",
      len(brake_failure.maintenance_records))