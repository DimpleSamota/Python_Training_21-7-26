import logging
import validation_module


# ---------------- Book Appointment ---------------- #

def book_appointment(appointments, patients, doctors):

    try:

        appointment_id = input("Enter Appointment ID: ")

        for appointment in appointments:

            if appointment["appointment_id"] == appointment_id:

                print("Appointment ID already exists.")
                logging.warning("Duplicate Appointment ID")
                return

        patient_id = input("Enter Patient ID: ")

        patient_name = ""

        for patient in patients:

            if patient["patient_id"] == patient_id:

                patient_name = patient["name"]
                break

        if patient_name == "":

            print("Patient ID does not exist.")
            return

        doctor_id = input("Enter Doctor ID: ")

        doctor_name = ""
        department = ""

        for doctor in doctors:

            if doctor["doctor_id"] == doctor_id:

                if doctor["availability_status"].lower() != "available":

                    print("Doctor is unavailable.")
                    return

                doctor_name = doctor["doctor_name"]
                department = doctor["department"]

                break

        if doctor_name == "":

            print("Doctor ID does not exist.")
            return

        appointment_date = input("Enter Appointment Date (DD-MM-YYYY): ")

        if not validation_module.validate_date(appointment_date):

            print("Invalid Date")
            return

        appointment_time = input("Enter Appointment Time (HH:MM AM/PM): ")

        if not validation_module.validate_time(appointment_time):

            print("Invalid Time")
            return

        for appointment in appointments:

            if appointment["doctor_id"] == doctor_id and \
               appointment["appointment_date"] == appointment_date and \
               appointment["appointment_time"] == appointment_time:

                print("Appointment Slot Already Booked.")
                return

        appointment = {

            "appointment_id": appointment_id,
            "patient_id": patient_id,
            "patient_name": patient_name,
            "doctor_id": doctor_id,
            "doctor_name": doctor_name,
            "department": department,
            "appointment_date": appointment_date,
            "appointment_time": appointment_time,
            "status": "Scheduled"

        }

        appointments.append(appointment)

        print("Appointment Booked Successfully.")

        logging.info(f"Appointment {appointment_id} Booked Successfully.")

    except ValueError:

        print("Invalid Input")

        logging.error("Invalid Appointment Input")

    except Exception as e:

        print(e)

        logging.exception("Unexpected Error")


# ---------------- View All Appointments ---------------- #

def view_all_appointments(appointments, patients, doctors):

    if len(appointments) == 0:

        print("No Appointment Records Found.")
        return

    print("\n========== ALL APPOINTMENTS ==========")

    for appointment in appointments:

        print(f"Appointment ID : {appointment['appointment_id']}")
        print(f"Patient ID     : {appointment['patient_id']}")
        print(f"Patient Name   : {appointment['patient_name']}")
        print(f"Doctor ID      : {appointment['doctor_id']}")
        print(f"Doctor Name    : {appointment['doctor_name']}")
        print(f"Department     : {appointment['department']}")
        print(f"Date           : {appointment['appointment_date']}")
        print(f"Time           : {appointment['appointment_time']}")
        print(f"Status         : {appointment['status']}")
        print("-----------------------------------------")
# ---------------- Cancel Appointment ---------------- #

def cancel_appointment(appointments):

    if len(appointments) == 0:

        print("No Appointment Records Found.")
        return

    appointment_id = input("Enter Appointment ID: ")

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:

            if appointment["status"] == "Completed":

                print("Completed Appointment Cannot Be Cancelled.")
                return

            if appointment["status"] == "Cancelled":

                print("Appointment Already Cancelled.")
                return

            appointment["status"] = "Cancelled"

            print("Appointment Cancelled Successfully.")

            logging.info(
                f"Appointment {appointment_id} Cancelled Successfully."
            )

            return

    print("Appointment ID Not Found.")

    logging.warning("Appointment Not Found.")


# ---------------- Complete Appointment ---------------- #

def complete_appointment(appointments):

    if len(appointments) == 0:

        print("No Appointment Records Found.")
        return

    appointment_id = input("Enter Appointment ID: ")

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:

            if appointment["status"] == "Cancelled":

                print("Cancelled Appointment Cannot Be Completed.")
                return

            if appointment["status"] == "Completed":

                print("Appointment Already Completed.")
                return

            appointment["status"] = "Completed"

            print("Appointment Completed Successfully.")

            logging.info(
                f"Appointment {appointment_id} Completed Successfully."
            )

            return

    print("Appointment ID Not Found.")

    logging.warning("Appointment Not Found.")