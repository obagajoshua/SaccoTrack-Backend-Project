class Vehicle:
    def __init__(self, registration, model, sacco):

        # plate number/reg validation
        if not registration.strip():
            raise ValueError("Plate number or registration cannot be empty")
        self.registration = registration
        self.model = model
        self.sacco = sacco
        self.maintenance_records = []
    
    def display_details(self):
        print(f"Registration/Plate Number: {self.registration}")
        print(f"Model: {self.model}")
        print(f"SACCO: {self.sacco.name if self.sacco else 'Not Registered'}")
        print(f"Maintenance records: {len(self.maintenance_records)}")