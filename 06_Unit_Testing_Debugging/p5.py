def check_age(age):
    if age < 18:
        raise ValueError("Too young")