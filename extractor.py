def extract_fields(text):
    fields = {
        "Policy Number": None,
        "Policyholder Name": None,
        "Effective Dates": None,
        "Incident Date": None,
        "Incident Time": None,
        "Location": None,
        "Description": None,
        "Claimant": None,
        "Contact Details": None,
        "Asset Type": None,
        "Asset ID": None,
        "Estimated Damage": None,
        "Claim Type": None,
        "Attachments": None,
        "Initial Estimate": None
    }

    for line in text.split("\n"):
        for key in fields:
            if line.startswith(key):
                fields[key] = line.split(":", 1)[1].strip()

    return fields