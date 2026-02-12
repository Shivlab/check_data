"""Document Schemas for Structured Extraction

Each document type has a defined schema with field names, types, and validation rules.
"""

import json

# ---------------------------------------------
#  DOCUMENT SCHEMAS
# ---------------------------------------------

DOCUMENT_SCHEMAS = {
    "aadhar_front": {
        "fields": {
            "name": {"type": "string", "required": True},
            "aadhaar_id": {"type": "string", "required": True},
            "dob": {"type": "date", "required": True, "format": "DD/MM/YYYY"},
            "gender": {"type": "enum", "required": True, "values": ["Male", "Female", "Transgender"]},
        },
        "description": "Aadhaar Card Front"
    },
    "aadhar_back": {
        "fields": {
            "address": {"type": "string", "required": True},
        },
        "description": "Aadhaar Card Back"
    },
    "pan_card": {
        "fields": {
            "name": {"type": "string", "required": True},
            "pan_id": {"type": "string", "required": True, "pattern": r"^[A-Z]{5}\d{4}[A-Z]$"},
            "father_name": {"type": "string", "required": True},
            "dob": {"type": "date", "required": True, "format": "DD/MM/YYYY"},
        },
        "description": "PAN Card"
    },
    "passport_front": {
        "fields": {
            "passport_no": {"type": "string", "required": True, "pattern": r"^[A-Z]\d{7}$"},
            "given_name": {"type": "string", "required": True},
            "surname": {"type": "string", "required": True},
            "dob": {"type": "date", "required": True, "format": "DD/MM/YYYY"},
            "gender": {"type": "enum", "required": True, "values": ["M", "F"]},
            "nationality": {"type": "string", "required": True},
            "pob": {"type": "string", "required": True},
            "poi": {"type": "string", "required": True},
            "date_of_issue": {"type": "date", "required": True, "format": "DD/MM/YYYY"},
            "date_of_expiry": {"type": "date", "required": True, "format": "DD/MM/YYYY"},
        },
        "description": "Passport Front"
    },
    "passport_back": {
        "fields": {
            "address": {"type": "string", "required": True},
        },
        "description": "Passport Back"
    },
}


def get_schema(doc_type):
    """Get schema for a document type"""
    return DOCUMENT_SCHEMAS.get(doc_type)


def get_fields(doc_type):
    """Get list of field names for a document type"""
    schema = get_schema(doc_type)
    if not schema:
        return []
    return list(schema["fields"].keys())


def get_extraction_prompt(doc_type):
    """Generate extraction prompt based on schema"""
    schema = get_schema(doc_type)
    if not schema:
        return None
    
    # Build JSON structure from schema
    json_structure = {}
    for field_name, field_info in schema["fields"].items():
        json_structure[field_name] = ""
    
    json_example = json.dumps(json_structure, indent=2)
    
    # Special handling for address fields
    if "address" in schema["fields"]:
        prompt = f"""Extract information from this {schema['description']} document.

IMPORTANT: For the address field, extract the COMPLETE address as a single string including all lines, street, city, state, PIN code. Do not break it into sub-fields. Return the entire address as one continuous string value.

Return ONLY valid JSON in this exact structure:
{json_example}

Rules:
- Extract all visible fields accurately
- Use empty string "" for missing fields
- Maintain exact field names as shown
- Ensure valid JSON format"""
    else:
        prompt = f"""Extract information from this {schema['description']} document.

Return ONLY valid JSON in this exact structure:
{json_example}

Rules:
- Extract all visible fields accurately
- Use empty string "" for missing fields
- Maintain exact field names as shown
- Ensure valid JSON format"""
    
    return prompt


def get_all_document_types():
    """Get list of all supported document types"""
    return list(DOCUMENT_SCHEMAS.keys())
