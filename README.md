Project Description - 
            SaccoTrack is an application designed to help matatu SACCOs manage their vehicles, financial records and maintenance records


Features and functionalities:
  1. Register and view registered SACCOs
  2. Register vehhicles under SACCOs
  3. Record and view vehicle remittances
  4. Calculate remittance shortfalls
  5. Record and view expenses
  6. REgister and view failure types
  7. Revord and view vehice maintenance history
  8. Save and retrieves data


Relationships:
  1. One-to-Many : One SACCO can have multiple vehicles
  2. Many-to-Many : Vehicles can experience multiple failure types, and each failure type can affect multiple
                    vehicles. MaintenanceRecord connects the two
  
  3. Inheritance : Remittance and Expense inherit common attributes and methods from FinancialRecord which are:
                                                                                                               date,
                                                                                                               amount, &
                                                                                                               description
                   The common method is:
                                         display_details()
  4. Encapsulation : class attributes are managed through validation methods and properties