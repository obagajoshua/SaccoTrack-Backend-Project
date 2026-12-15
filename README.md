
       Sacco              -SACCO info                       --one sacco can have multiple vehicles(one-to-many)
       Vehicle            -Vehicle info                     --multiple vehicles can have multiple types of failures(many-to-many)
       Remittance         -Daily remittance records         --
       Expense            -Expense records
       MaintenanceRecord  -Individual Maintenance incidents
       Failure            -Types of mechanical Failures
       FinancialRecord    -Parent class for financial records --FinancialRecord -> Remittance, Expense(Inheritance); both financial records share common attributes

Encapsulation;
             Protect important data such as vehicle reg. and financial amounts

Vehicle;
       Attributes: registration
                   model
                   sacco
                   failures
                   maintenance_records
       Methods:
                   display_details()
                   add_failure()
                   add_maintenance_record()
 Relationships: 
       One Sacco -> several vehicles
       multiple vehicles -> multiple failure types

MaintenanceRecord;
                 Attributes: vehicle 
                             date
                             cost
                             maintenance_type
                             description
                             next_service
        Method:
               display_details()
  Relationships:
       -maintenance record can belong to one vehicle
       -each vehicle can have multiple maintenance_records
  Encapsulation: 
       -validate cost, date and vehicle reg.


One-to-many: SACCO > Vehicles.
One-to-many: Vehicle > MaintenanceRecords.
Many-to-many: Vehicle > FailureType.
Inheritance: FinancialRecord > Remittance and Expense.
Encapsulation: protecting registration numbers and financial amounts


1\. Sacco

Attributes:

        * `name`

        * `registration_number`

        * `vehicles`

Methods:

        * `add_vehicle()`

        * `remove_vehicle()`

        * `display_details()`

2\. Vehicle

Attributes:

        * `registration`

        * `model`

        * `sacco_id`

Methods:

            \- `display_details()`

3\. FinancialRecord (parent)

            Shared attributes:

            * `date`

            * `amount`

            * `description`

Shared methods:

            \- `display_details()`

4\. Remittance (child)

            Additional attributes:

            * `vehicle_id`

            * `expected_amount`

Additional methods:

\- `calculate_shortfall()`

Here, the inherited `amount` represents the actual amount received.

5\. Expense (child)

                Additional attributes:

                * `category`

                * `payment_method`

Additional methods:

                \- `display_details()`

6\. FailureType

                    Attributes:

                    * `name`

                    * `description`

Methods:

                    \- `display_details()`

7\. MaintenanceRecord

Attributes:

                    * `vehicle_id`

                    * `failure_type_id`

                    * `date`

                    * `cost`

                    * `description`

                    * `next_service`

Methods:

                    \- `display_details()`


