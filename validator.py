def find_missing_fields(fields):
    missing = []
    for key, value in fields.items():
        if not value:
            missing.append(key)
    return missing