import json
import re

def extract_fields(text):
    extracted = {}

    def find(pattern, field_name):
        match = re.search(pattern, text, re.IGNORECASE)
        extracted[field_name] = match.group(1).strip() if match else None

    find(r"POLICY NUMBER[:\s]*([A-Z0-9\-]+)", "policy_number")
    find(r"NAME OF INSURED:\s*([A-Z ]+)", "policyholder_name")
    find(r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})", "date_of_loss")
    find(r"LOCATION OF LOSS.*?:\s*(.*)", "location")
    find(r"DESCRIPTION OF ACCIDENT.*?:\s*(.*)", "description")
    find(r"ESTIMATE AMOUNT[:\s]*\$?([\d,]+)", "estimated_damage")

    extracted["asset_type"] = "Automobile"

    if extracted["estimated_damage"]:
        extracted["estimated_damage"] = int(
            extracted["estimated_damage"].replace(",", "")
        )

    if extracted["description"] and "injur" in extracted["description"].lower():
        extracted["claim_type"] = "injury"
    else:
        extracted["claim_type"] = "vehicle"

    return extracted


def route_claim(extracted):
    mandatory_fields = [
        "policy_number",
        "policyholder_name",
        "date_of_loss",
        "location",
        "claim_type",
        "estimated_damage"
    ]

    missing_fields = [
        field for field in mandatory_fields if not extracted.get(field)
    ]

    description = extracted.get("description", "").lower()

    if missing_fields:
        return "Manual Review", missing_fields, "Mandatory fields are missing."

    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation Flag", [], "Suspicious keywords found in description."

    if extracted["claim_type"] == "injury":
        return "Specialist Queue", [], "Claim involves injury."

    if extracted["estimated_damage"] < 25000:
        return "Fast-track", [], "Estimated damage is below 25,000."

    return "Standard Processing", [], "Default routing applied."


if __name__ == "__main__":
    with open("sample_fnol.txt", "r") as f:
        text = f.read()

    extracted = extract_fields(text)
    route, missing, reason = route_claim(extracted)

    output = {
        "extractedFields": extracted,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }

    with open("sample_output.json", "w") as f:
        json.dump(output, f, indent=2)

    print(json.dumps(output, indent=2))
