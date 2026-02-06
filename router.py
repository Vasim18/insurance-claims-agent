def route_claim(fields, missing_fields):
    description = (fields.get("Description") or "").lower()
    claim_type = (fields.get("Claim Type") or "").lower()
    damage = fields.get("Estimated Damage")

    if missing_fields:
        return "Manual Review", "Some mandatory fields are missing"

    if "fraud" in description or "inconsistent" in description or "staged" in description:
        return "Investigation Flag", "Suspicious keywords found"

    if claim_type == "injury":
        return "Specialist Queue", "Claim involves injury"

    if damage and int(damage) < 25000:
        return "Fast-track", "Damage below ₹25,000"

    return "Standard Processing", "No special conditions met"
