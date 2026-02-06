import json
from extractor import extract_fields
from validator import find_missing_fields
from router import route_claim

# Read FNOL file
with open("sample_fnol.txt", "r") as file:
    text = file.read()

# Extract data
extracted_fields = extract_fields(text)

# Validate fields
missing_fields = find_missing_fields(extracted_fields)

# Route claim
route, reason = route_claim(extracted_fields, missing_fields)

# Final Output
output = {
    "extractedFields": extracted_fields,
    "missingFields": missing_fields,
    "recommendedRoute": route,
    "reasoning": reason
}

print(json.dumps(output, indent=4))
