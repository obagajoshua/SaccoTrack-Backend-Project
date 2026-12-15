class FailureType:
    def __init__(self, name, description):
        if not name.strip():
            raise ValueError("Failure type cannot be empty")
        
        self.name = name     # e.g brake failure
        self.description = description # e.g worn brake pads
        self.maintenance_records = []  # list of incidents involving this failure type - this allows one vehicle to be connected to multiple maintenance records
    
    def display_details(self):
        print(f"Failure type: {self.name}")
        print(f"Description: {self.description}")
        print(f"Number of incidents: {len(self.maintenance_records)}")