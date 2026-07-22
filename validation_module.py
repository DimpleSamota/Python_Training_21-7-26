def validate_patient_id(patient_id):

    return (
        patient_id != ""
        and len(patient_id) <= 20
    )


def validate_name(name):

    return (
        name != ""
        and name.replace(" ", "").isalpha()
    )


def validate_age(age):

    return 0 < age <= 120


def validate_gender(gender):

    return gender.lower() in [
        "male",
        "female",
        "other"
    ]


def validate_contact_number(contact_number):

    return (
        contact_number.isdigit()
        and len(contact_number) == 10
    )


def validate_blood_group(blood_group):

    valid_groups = [
        "A+",
        "A-",
        "B+",
        "B-",
        "AB+",
        "AB-",
        "O+",
        "O-"
    ]

    return blood_group in valid_groups