import re
from datetime import datetime


def validate_patient_id(patient_id):

    if patient_id.strip() == "":
        return False

    return True


def validate_name(name):

    if re.fullmatch(r"[A-Za-z ]+", name):
        return True

    return False


def validate_age(age):

    if 1 <= age <= 120:
        return True

    return False


def validate_gender(gender):

    gender = gender.lower()

    if gender in ["male", "female", "other"]:
        return True

    return False


def validate_contact_number(contact):

    if re.fullmatch(r"\d{10}", contact):
        return True

    return False


def validate_blood_group(blood_group):

    valid_groups = [
        "A+", "A-", "B+", "B-",
        "AB+", "AB-",
        "O+", "O-"
    ]

    if blood_group.upper() in valid_groups:
        return True

    return False


def validate_amount(amount):

    if amount >= 0:
        return True

    return False


def validate_date(date):

    try:

        datetime.strptime(date, "%d-%m-%Y")

        return True

    except ValueError:

        return False


def validate_time(time):

    try:

        datetime.strptime(time, "%I:%M %p")

        return True

    except ValueError:

        return False


def validate_status(status, valid_status):

    if status.lower() in [i.lower() for i in valid_status]:
        return True

    return False