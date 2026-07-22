import logging

import patient_module
import doctor_module
import appointment_module
import billing_module
import report_module

patients = []
doctors = []
appointments = []
bills = []

logging.basicConfig(
    filename="healthcare.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

while True:

    try:

        print("\n============================================")
        print("      Healthcare Management System")
        print("============================================")

        print("1. Register Patient")
        print("2. View All Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Add Doctor")
        print("7. View All Doctors")
        print("8. Book Appointment")
        print("9. View All Appointments")
        print("10. Cancel Appointment")
        print("11. Complete Appointment")
        print("12. Generate Patient Bill")
        print("13. View All Bills")
        print("14. Display Healthcare Reports")
        print("15. Exit")

        choice = int(input("\nEnter Your Choice : "))

        logging.info(f"Menu Choice Selected : {choice}")

        if choice == 1:

            patient_module.register_patient()

        elif choice == 2:

            patient_module.view_all_patients()

        elif choice == 3:

            patient_module.search_patient()

        elif choice == 4:

            patient_module.update_patient()

        elif choice == 5:

            patient_module.delete_patient()

        elif choice == 6:

            doctor_module.add_doctor()

        elif choice == 7:

            doctor_module.view_all_doctors()

        elif choice == 8:

            appointment_module.book_appointment()

        elif choice == 9:

            appointment_module.view_all_appointments()

        elif choice == 10:

            appointment_module.cancel_appointment()

        elif choice == 11:

            appointment_module.complete_appointment()

        elif choice == 12:

            billing_module.generate_bill()

        elif choice == 13:

            billing_module.view_all_bills()

        elif choice == 14:

            report_module.generate_healthcare_reports()

        elif choice == 15:

            logging.info("Application Closed Successfully")

            print("\nThank You")

            break

        else:

            print("Invalid Choice")

            logging.warning(
                "Invalid Menu Choice"
            )

    except ValueError:

        print("Please Enter Numeric Value.")

        logging.error(
            "Invalid Menu Input"
        )

    except Exception as e:

        print(e)

        logging.exception(
            "Unexpected Error"
        )