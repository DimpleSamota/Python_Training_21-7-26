from database_connection import (
    get_database_connection
)

from logger_config import (
    application_logger,
    exception_logger
)


def generate_bill():

    connection = None
    cursor = None

    try:

        bill_id = input(
            "Enter Bill ID: "
        ).strip()

        patient_id = input(
            "Enter Patient ID: "
        ).strip()

        appointment_id = input(
            "Enter Appointment ID: "
        ).strip()

        consultation_fee = float(
            input(
                "Enter Consultation Fee: "
            )
        )

        medicine_charge = float(
            input(
                "Enter Medicine Charge: "
            )
        )

        test_charge = float(
            input(
                "Enter Test Charge: "
            )
        )

        total_bill = (
            consultation_fee
            + medicine_charge
            + test_charge
        )

        payment_status = input(
            "Enter Payment Status: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        patient_query = """
        SELECT patient_id
        FROM patients
        WHERE patient_id = %s
        """

        cursor.execute(
            patient_query,
            (patient_id,)
        )

        if cursor.fetchone() is None:

            print(
                "Patient does not exist."
            )

            return

        appointment_query = """
        SELECT appointment_id
        FROM appointments
        WHERE appointment_id = %s
        """

        cursor.execute(
            appointment_query,
            (appointment_id,)
        )

        if cursor.fetchone() is None:

            print(
                "Appointment does not exist."
            )

            return

        insert_query = """
        INSERT INTO bills
        (
            bill_id,
            patient_id,
            appointment_id,
            consultation_fee,
            medicine_charge,
            test_charge,
            total_bill,
            payment_status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            insert_query,
            (
                bill_id,
                patient_id,
                appointment_id,
                consultation_fee,
                medicine_charge,
                test_charge,
                total_bill,
                payment_status
            )
        )

        connection.commit()

        print(
            f"Bill generated successfully."
        )

        print(
            f"Total Bill: {total_bill}"
        )

    except ValueError as error:

        print(
            "Please enter valid numeric values."
        )

        exception_logger.exception(
            "Invalid billing input: %s",
            error
        )

    except Exception as error:

        print(
            "Error while generating bill:",
            error
        )

        exception_logger.exception(
            "Billing error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def view_all_bills():

    connection = None
    cursor = None

    try:

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor(
            dictionary=True
        )

        cursor.execute(
            "SELECT * FROM bills"
        )

        bills = cursor.fetchall()

        if len(bills) == 0:

            print(
                "No bills found."
            )

            return

        for bill in bills:

            print("\n" + "-" * 50)

            for key, value in bill.items():

                print(
                    f"{key}: {value}"
                )

    except Exception as error:

        print(
            "Error while viewing bills:",
            error
        )

        exception_logger.exception(
            "Bill view error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()