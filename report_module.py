from database_connection import (
    get_database_connection
)

from logger_config import (
    application_logger,
    exception_logger
)


def generate_healthcare_reports():

    connection = None
    cursor = None

    try:

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM patients"
        )

        total_patients = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM doctors"
        )

        total_doctors = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM appointments"
        )

        total_appointments = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM bills"
        )

        total_bills = cursor.fetchone()[0]

        print("\n" + "=" * 50)

        print(
            "HEALTHCARE MANAGEMENT REPORT"
        )

        print("=" * 50)

        print(
            f"Total Patients: {total_patients}"
        )

        print(
            f"Total Doctors: {total_doctors}"
        )

        print(
            f"Total Appointments: {total_appointments}"
        )

        print(
            f"Total Bills: {total_bills}"
        )

        print("=" * 50)

        application_logger.info(
            "Healthcare report generated successfully."
        )

    except Exception as error:

        print(
            "Error while generating report:",
            error
        )

        exception_logger.exception(
            "Report generation error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()