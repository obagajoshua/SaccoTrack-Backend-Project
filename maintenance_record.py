class MaintenanceRecord:
    def __init__(self, vehicle, failure_type, date, cost, description):

        if cost < 0:
            raise ValueError("Maintenance cost cannot be negative")
        if not description.strip():
            raise ValueError("Description cannot be empty")
        
        self.vehicle = vehicle
        self.failure_type = failure_type
        self.date = date
        self.cost = cost
        self.description = description

        #connecting a record to its vehicle
        vehicle.maintenance_records.append(self)
        #record to its failure type
        failure_type.maintenance_records.append(self)

    def display_details(self):
        print(f"Vehicle: {self.vehicle.registration}")
        print(f"Failure: {self.failure_type.name}")
        print(f"Date: {self.date}")
        print(f"Cost: KES {self.cost}")
        print(f"Description: {self.description}")