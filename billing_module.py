import logging
import validation_module


# ---------------- Generate Bill ---------------- #

def generate_bill(bills, appointments, patients):

    try:

        bill_id = input("Enter Bill ID: ")

        for bill in bills:

            if bill["bill_id"] == bill_id:

                print("Bill ID already exists.")
                logging.warning(f"Duplicate Bill ID {bill_id}")
                return

        appointment_id = input("Enter Appointment ID: ")

        appointment_found = None

        for appointment in appointments:

            if appointment["appointment_id"] == appointment_id:

                appointment_found = appointment
                break

        if appointment_found is None:

            print("Appointment Not Found.")
            return

        if appointment_found["status"] != "Completed":

            print("Bill can be generated only after appointment completion.")
            return

        patient_id = appointment_found["patient_id"]

        patient_name = appointment_found["patient_name"]

        doctor_name = appointment_found["doctor_name"]

        consultation_fee = float(input("Enter Consultation Fee: "))

        if not validation_module.validate_amount(consultation_fee):

            print("Invalid Amount")
            return

        medicine_charge = float(input("Enter Medicine Charge: "))

        if not validation_module.validate_amount(medicine_charge):

            print("Invalid Amount")
            return

        test_charge = float(input("Enter Test Charge: "))

        if not validation_module.validate_amount(test_charge):

            print("Invalid Amount")
            return

        total_bill = consultation_fee + medicine_charge + test_charge

        payment_status = input("Enter Payment Status (Paid/Unpaid): ")

        if not validation_module.validate_status(
                payment_status,
                ["Paid", "Unpaid"]):

            print("Invalid Payment Status")
            return

        bill = {

            "bill_id": bill_id,
            "appointment_id": appointment_id,
            "patient_id": patient_id,
            "patient_name": patient_name,
            "doctor_name": doctor_name,
            "consultation_fee": consultation_fee,
            "medicine_charge": medicine_charge,
            "test_charge": test_charge,
            "total_bill": total_bill,
            "payment_status": payment_status

        }

        bills.append(bill)

        print("Bill Generated Successfully.")

        logging.info(f"Bill {bill_id} Generated Successfully.")

    except ValueError:

        print("Invalid Input")

        logging.error("Invalid Bill Input")

    except Exception as e:

        print(e)

        logging.exception("Unexpected Error")


# ---------------- View All Bills ---------------- #

def view_all_bills(bills, patients):

    if len(bills) == 0:

        print("No Bills Found.")

        return

    print("\n========== ALL BILLS ==========")

    for bill in bills:

        print(f"Bill ID            : {bill['bill_id']}")
        print(f"Appointment ID     : {bill['appointment_id']}")
        print(f"Patient ID         : {bill['patient_id']}")
        print(f"Patient Name       : {bill['patient_name']}")
        print(f"Doctor Name        : {bill['doctor_name']}")
        print(f"Consultation Fee   : {bill['consultation_fee']}")
        print(f"Medicine Charge    : {bill['medicine_charge']}")
        print(f"Test Charge        : {bill['test_charge']}")
        print(f"Total Bill         : {bill['total_bill']}")
        print(f"Payment Status     : {bill['payment_status']}")
        print("----------------------------------------")


# ---------------- Update Payment Status ---------------- #

def update_payment_status(bills):

    if len(bills) == 0:

        print("No Bills Found.")
        return

    bill_id = input("Enter Bill ID: ")

    for bill in bills:

        if bill["bill_id"] == bill_id:

            status = input("Enter New Status (Paid/Unpaid): ")

            if not validation_module.validate_status(
                    status,
                    ["Paid", "Unpaid"]):

                print("Invalid Status")
                return

            bill["payment_status"] = status

            print("Payment Status Updated Successfully.")

            logging.info(f"Bill {bill_id} Updated.")

            return

    print("Bill ID Not Found.")

    logging.warning(f"Bill {bill_id} Not Found.")


# ---------------- Search Bill ---------------- #

def search_patient_bill(bills):

    if len(bills) == 0:

        print("No Bills Found.")
        return

    patient_id = input("Enter Patient ID: ")

    found = False

    for bill in bills:

        if bill["patient_id"] == patient_id:

            print(bill)

            found = True

    if not found:

        print("Bill Not Found.")

        logging.warning(f"No Bill Found For Patient {patient_id}")