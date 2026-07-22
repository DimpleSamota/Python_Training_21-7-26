import logging
import validation_module


# ---------------- Add Doctor ---------------- #

def add_doctor(doctors):

    try:

        doctor_id = input("Enter Doctor ID: ")

        for doctor in doctors:

            if doctor["doctor_id"] == doctor_id:

                print("Doctor ID already exists.")

                logging.warning(f"Duplicate Doctor ID {doctor_id}")

                return

        doctor_name = input("Enter Doctor Name: ")

        if not validation_module.validate_name(doctor_name):

            print("Invalid Doctor Name")
            return

        department = input("Enter Department: ")

        consultation_fee = float(
            input("Enter Consultation Fee: ")
        )

        if not validation_module.validate_amount(consultation_fee):

            print("Invalid Consultation Fee")
            return

        availability_status = input(
            "Enter Availability (Available/Unavailable/On Leave): "
        )

        if not validation_module.validate_status(
                availability_status,
                ["Available", "Unavailable", "On Leave"]):

            print("Invalid Status")
            return

        doctor = {

            "doctor_id": doctor_id,
            "doctor_name": doctor_name,
            "department": department,
            "consultation_fee": consultation_fee,
            "availability_status": availability_status

        }

        doctors.append(doctor)

        print("Doctor Added Successfully.")

        logging.info(
            f"Doctor {doctor_id} added successfully."
        )

    except ValueError:

        print("Invalid Input")

        logging.error(
            "Invalid input while adding doctor."
        )

    except Exception as e:

        print(e)

        logging.exception(
            "Unexpected Error"
        )


# ---------------- View All Doctors ---------------- #

def view_all_doctors(doctors):

    if len(doctors) == 0:

        print("No Doctor Records Found.")

        return

    print("\n========== ALL DOCTORS ==========")

    for doctor in doctors:

        print(f"Doctor ID           : {doctor['doctor_id']}")
        print(f"Doctor Name         : {doctor['doctor_name']}")
        print(f"Department          : {doctor['department']}")
        print(f"Consultation Fee    : {doctor['consultation_fee']}")
        print(f"Availability Status : {doctor['availability_status']}")
        print("----------------------------------------")


# ---------------- Search Doctor ---------------- #

def search_doctor(doctors):

    if len(doctors) == 0:

        print("No Doctor Records Found.")

        return

    print("\nSearch Doctor By")
    print("1. Doctor ID")
    print("2. Doctor Name")
    print("3. Department")
    print("4. Availability Status")

    choice = int(input("Enter Choice: "))

    value = input("Enter Search Value: ").lower()

    found = False

    for doctor in doctors:

        if choice == 1 and doctor["doctor_id"].lower() == value:

            print(doctor)

            found = True

        elif choice == 2 and doctor["doctor_name"].lower() == value:

            print(doctor)

            found = True

        elif choice == 3 and doctor["department"].lower() == value:

            print(doctor)

            found = True

        elif choice == 4 and doctor["availability_status"].lower() == value:

            print(doctor)

            found = True

    if not found:

        print("Doctor Not Found.")

        logging.warning("Doctor Search Failed")