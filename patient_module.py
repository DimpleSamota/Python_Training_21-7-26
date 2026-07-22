from database_connection import (
    get_database_connection
)

from logger_config import (
    application_logger,
    exception_logger
)

import validation_module


def register_patient():

    connection = None
    cursor = None

    try:

        patient_id = input(
            "Enter Patient ID: "
        ).strip()

        if not validation_module.validate_patient_id(
            patient_id
        ):

            print(
                "Invalid Patient ID."
            )

            return

        name = input(
            "Enter Patient Name: "
        ).strip()

        if not validation_module.validate_name(
            name
        ):

            print(
                "Invalid Patient Name."
            )

            return

        age = int(
            input(
                "Enter Patient Age: "
            )
        )

        if not validation_module.validate_age(
            age
        ):

            print(
                "Invalid Age."
            )

            return

        gender = input(
            "Enter Gender: "
        ).strip()

        if not validation_module.validate_gender(
            gender
        ):

            print(
                "Invalid Gender."
            )

            return

        contact_number = input(
            "Enter Contact Number: "
        ).strip()

        if not validation_module.validate_contact_number(
            contact_number
        ):

            print(
                "Invalid Contact Number."
            )

            return

        city = input(
            "Enter City: "
        ).strip()

        blood_group = input(
            "Enter Blood Group: "
        ).strip().upper()

        if not validation_module.validate_blood_group(
            blood_group
        ):

            print(
                "Invalid Blood Group."
            )

            return

        disease = input(
            "Enter Disease: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        check_query = """
        SELECT patient_id
        FROM patients
        WHERE patient_id = %s
        """

        cursor.execute(
            check_query,
            (patient_id,)
        )

        if cursor.fetchone() is not None:

            print(
                "Patient already exists."
            )

            return

        insert_query = """
        INSERT INTO patients
        (
            patient_id,
            name,
            age,
            gender,
            contact_number,
            city,
            blood_group,
            disease
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            insert_query,
            (
                patient_id,
                name,
                age,
                gender,
                contact_number,
                city,
                blood_group,
                disease
            )
        )

        connection.commit()

        print(
            "Patient Registered Successfully."
        )

        application_logger.info(
            "Patient %s registered successfully.",
            patient_id
        )

    except ValueError as error:

        print(
            "Please enter valid numeric values."
        )

        exception_logger.exception(
            "Invalid patient input: %s",
            error
        )

    except Exception as error:

        print(
            "Error while registering patient:",
            error
        )

        exception_logger.exception(
            "Patient registration error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def view_all_patients():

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
            "SELECT * FROM patients"
        )

        patients = cursor.fetchall()

        if len(patients) == 0:

            print(
                "No patient records found."
            )

            return

        for patient in patients:

            print("\n" + "-" * 50)

            for key, value in patient.items():

                print(
                    f"{key}: {value}"
                )

    except Exception as error:

        print(
            "Error while viewing patients:",
            error
        )

        exception_logger.exception(
            "Error while viewing patients: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def search_patient():

    connection = None
    cursor = None

    try:

        patient_id = input(
            "Enter Patient ID to search: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor(
            dictionary=True
        )

        query = """
        SELECT *
        FROM patients
        WHERE patient_id = %s
        """

        cursor.execute(
            query,
            (patient_id,)
        )

        patient = cursor.fetchone()

        if patient is None:

            print(
                "Patient not found."
            )

            return

        print("\nPatient Found")

        for key, value in patient.items():

            print(
                f"{key}: {value}"
            )

    except Exception as error:

        print(
            "Error while searching patient:",
            error
        )

        exception_logger.exception(
            "Patient search error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def update_patient():

    connection = None
    cursor = None

    try:

        patient_id = input(
            "Enter Patient ID to update: "
        ).strip()

        new_contact = input(
            "Enter New Contact Number: "
        ).strip()

        new_city = input(
            "Enter New City: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        UPDATE patients
        SET contact_number = %s,
            city = %s
        WHERE patient_id = %s
        """

        cursor.execute(
            query,
            (
                new_contact,
                new_city,
                patient_id
            )
        )

        connection.commit()

        if cursor.rowcount == 0:

            print(
                "Patient not found."
            )

        else:

            print(
                "Patient updated successfully."
            )

    except Exception as error:

        print(
            "Error while updating patient:",
            error
        )

        exception_logger.exception(
            "Patient update error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


def delete_patient():

    connection = None
    cursor = None

    try:

        patient_id = input(
            "Enter Patient ID to delete: "
        ).strip()

        connection = get_database_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
        DELETE FROM patients
        WHERE patient_id = %s
        """

        cursor.execute(
            query,
            (patient_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:

            print(
                "Patient not found."
            )

        else:

            print(
                "Patient deleted successfully."
            )

    except Exception as error:

        print(
            "Error while deleting patient:",
            error
        )

        exception_logger.exception(
            "Patient deletion error: %s",
            error
        )

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()