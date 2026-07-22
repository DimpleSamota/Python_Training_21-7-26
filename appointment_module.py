from database_connection import (
    get_database_connection
)

from logger_config import (
    application_logger,
    exception_logger
)


def book_appointment():

    connection = None
    cursor = None

    try:

        appointment_id = input(
            "Enter Appointment ID: "
        ).strip()

        patient_id = input(
            "Enter Patient ID: "
        ).strip()

        doctor_id = input(
            "Enter Doctor ID: "
        ).strip()

        appointment_date = input(
            "Enter Appointment Date: "
        ).strip()

        appointment_time = input(
            "Enter Appointment Time: "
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

        doctor_query = """
        SELECT doctor_id
        FROM doctors
        WHERE doctor_id = %s
        """

        cursor.execute(
            doctor_query,
            (doctor_id,)
        )

        if cursor.fetchone() is None:

            print(
                "Doctor does not exist."
            )

            return

        insert_query = """
        INSERT INTO appointments
        (
            appointment_id,
            patient_id,
            doctor_id,
            appointment_date,
            appointment_time,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            insert_query,
            (
                appointment_id,
                patient_id,
                doctor_id,
                appointment_date,
                appointment_time,
                "Scheduled"
            )
        )

        connection.commit()

        print(
            "Appointment booked successfully."
        )

    except Exception as error:

        print(
            "Error while booking appointment:",
            error
        )

        exception_logger.exception(
            "Appointment booking error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def view_all_appointments():

    connection = None
    cursor = None

    try:

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT
            a.appointment_id,
            p.name AS patient_name,
            d.doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.status
        FROM appointments a
        JOIN patients p
            ON a.patient_id = p.patient_id
        JOIN doctors d
            ON a.doctor_id = d.doctor_id
        """

        cursor.execute(query)

        appointments = cursor.fetchall()

        if len(appointments) == 0:

            print(
                "No appointments found."
            )

            return

        for appointment in appointments:

            print("\n" + "-" * 50)

            for key, value in appointment.items():

                print(
                    f"{key}: {value}"
                )

    except Exception as error:

        print(
            "Error while viewing appointments:",
            error
        )

        exception_logger.exception(
            "Appointment view error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def cancel_appointment():

    update_appointment_status(
        "Cancelled"
    )


def complete_appointment():

    update_appointment_status(
        "Completed"
    )


def update_appointment_status(
    status
):

    connection = None
    cursor = None

    try:

        appointment_id = input(
            "Enter Appointment ID: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        UPDATE appointments
        SET status = %s
        WHERE appointment_id = %s
        """

        cursor.execute(
            query,
            (
                status,
                appointment_id
            )
        )

        connection.commit()

        if cursor.rowcount == 0:

            print(
                "Appointment not found."
            )

        else:

            print(
                f"Appointment {status.lower()} successfully."
            )

    except Exception as error:

        print(
            "Error while updating appointment:",
            error
        )

        exception_logger.exception(
            "Appointment status error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()