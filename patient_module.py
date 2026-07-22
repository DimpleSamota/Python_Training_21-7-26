import logging
import validation_module


# ---------------- Register Patient ---------------- #

def register_patient(patients):

    try:

        patient_id = input("Enter Patient ID: ")

        if not validation_module.validate_patient_id(patient_id):
            print("Invalid Patient ID")
            return

        for patient in patients:

            if patient["patient_id"] == patient_id:

                print("Patient ID already exists.")

                logging.warning(f"Duplicate Patient ID {patient_id}")

                return

        name = input("Enter Patient Name: ")

        if not validation_module.validate_name(name):

            print("Invalid Name")
            return

        age = int(input("Enter Age: "))

        if not validation_module.validate_age(age):

            print("Invalid Age")
            return

        gender = input("Enter Gender: ")

        if not validation_module.validate_gender(gender):

            print("Invalid Gender")
            return

        contact = input("Enter Contact Number: ")

        if not validation_module.validate_contact_number(contact):

            print("Invalid Contact Number")
            return

        city = input("Enter City: ")

        blood_group = input("Enter Blood Group: ")

        if not validation_module.validate_blood_group(blood_group):

            print("Invalid Blood Group")
            return

        disease = input("Enter Disease: ")

        patient = {

            "patient_id": patient_id,
            "name": name,
            "age": age,
            "gender": gender,
            "contact_number": contact,
            "city": city,
            "blood_group": blood_group.upper(),
            "disease": disease

        }

        patients.append(patient)

        print("Patient Registered Successfully.")

        logging.info(f"Patient {patient_id} registered successfully.")

    except ValueError:

        print("Invalid Input")

        logging.error("Invalid Input while registering patient.")

    except Exception as e:

        print(e)

        logging.exception("Unexpected Error")


# ---------------- View All Patients ---------------- #

def view_all_patients(patients):

    if len(patients) == 0:

        print("No Patient Records Found.")

        return

    print("\n========== ALL PATIENTS ==========")

    for patient in patients:

        print(f"Patient ID      : {patient['patient_id']}")
        print(f"Name            : {patient['name']}")
        print(f"Age             : {patient['age']}")
        print(f"Gender          : {patient['gender']}")
        print(f"Contact Number  : {patient['contact_number']}")
        print(f"City            : {patient['city']}")
        print(f"Blood Group     : {patient['blood_group']}")
        print(f"Disease         : {patient['disease']}")
        print("--------------------------------------")


# ---------------- Search Patient ---------------- #

def search_patient(patients):

    if len(patients) == 0:

        print("No Patient Records Found.")

        return

    print("\nSearch Patient By")
    print("1. Patient ID")
    print("2. Patient Name")
    print("3. Contact Number")
    print("4. City")
    print("5. Disease")
    print("6. Blood Group")

    choice = int(input("Enter Choice: "))

    value = input("Enter Search Value: ").lower()

    found = False

    for patient in patients:

        if choice == 1 and patient["patient_id"].lower() == value:
            print(patient)
            found = True

        elif choice == 2 and patient["name"].lower() == value:
            print(patient)
            found = True

        elif choice == 3 and patient["contact_number"] == value:
            print(patient)
            found = True

        elif choice == 4 and patient["city"].lower() == value:
            print(patient)
            found = True

        elif choice == 5 and patient["disease"].lower() == value:
            print(patient)
            found = True

        elif choice == 6 and patient["blood_group"].lower() == value:
            print(patient)
            found = True

    if not found:

        print("Patient Not Found.")

        logging.warning("Patient Search Failed")


# ---------------- Update Patient ---------------- #

def update_patient(patients):

    patient_id = input("Enter Patient ID: ")

    for patient in patients:

        if patient["patient_id"] == patient_id:

            patient["name"] = input("Enter New Name: ")

            patient["age"] = int(input("Enter New Age: "))

            patient["contact_number"] = input("Enter New Contact Number: ")

            patient["city"] = input("Enter New City: ")

            patient["blood_group"] = input("Enter New Blood Group: ").upper()

            patient["disease"] = input("Enter New Disease: ")

            print("Patient Updated Successfully.")

            logging.info(f"Patient {patient_id} Updated")

            return

    print("Patient ID Not Found.")

    logging.warning("Patient Update Failed")


# ---------------- Delete Patient ---------------- #

def delete_patient(patients, appointments):

    patient_id = input("Enter Patient ID: ")

    for appointment in appointments:

        if appointment["patient_id"] == patient_id and appointment["status"] == "Scheduled":

            print("Patient has Scheduled Appointment.")
            return

    for patient in patients:

        if patient["patient_id"] == patient_id:

            confirm = input("Are You Sure (Y/N): ")

            if confirm.upper() == "Y":

                patients.remove(patient)

                print("Patient Deleted Successfully.")

                logging.info(f"Patient {patient_id} Deleted")

            return

    print("Patient ID Not Found.")

    logging.warning("Patient Delete Failed")