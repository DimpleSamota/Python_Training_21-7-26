import logging


# ---------------- Healthcare Reports ---------------- #

def generate_healthcare_reports(
        patients,
        doctors,
        appointments,
        bills
):

    print("\n========== HEALTHCARE REPORT ==========")

    print(f"Total Patients           : {len(patients)}")
    print(f"Total Doctors            : {len(doctors)}")
    print(f"Total Appointments       : {len(appointments)}")
    print(f"Total Bills Generated    : {len(bills)}")

    completed = 0
    scheduled = 0
    cancelled = 0

    for appointment in appointments:

        if appointment["status"] == "Completed":

            completed += 1

        elif appointment["status"] == "Scheduled":

            scheduled += 1

        elif appointment["status"] == "Cancelled":

            cancelled += 1

    print(f"Completed Appointments   : {completed}")
    print(f"Scheduled Appointments   : {scheduled}")
    print(f"Cancelled Appointments   : {cancelled}")

    revenue = 0
    paid = 0
    unpaid = 0

    for bill in bills:

        revenue += bill["total_bill"]

        if bill["payment_status"].lower() == "paid":

            paid += 1

        else:

            unpaid += 1

    print(f"Total Revenue            : {revenue}")
    print(f"Paid Bills               : {paid}")
    print(f"Unpaid Bills             : {unpaid}")

    print("========================================")

    logging.info("Healthcare Report Generated Successfully.")