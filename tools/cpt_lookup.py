# CPT Lookup Tool - translates billing codes and provides Medicare benchmark rates
# In a full production system this would query the live CMS Medicare dataset
# For this project we use a representative sample of the most common CPT codes

CPT_DATABASE = {
    "99285": {
        "description": "Emergency department visit - high complexity",
        "medicare_rate": 215.00,
        "category": "Emergency Services"
    },
    "99284": {
        "description": "Emergency department visit - moderate complexity",
        "medicare_rate": 148.00,
        "category": "Emergency Services"
    },
    "99283": {
        "description": "Emergency department visit - low complexity",
        "medicare_rate": 96.00,
        "category": "Emergency Services"
    },
    "71046": {
        "description": "Chest X-ray, 2 views",
        "medicare_rate": 43.00,
        "category": "Radiology"
    },
    "36415": {
        "description": "Routine blood draw",
        "medicare_rate": 3.00,
        "category": "Laboratory"
    },
    "80053": {
        "description": "Comprehensive metabolic panel",
        "medicare_rate": 14.00,
        "category": "Laboratory"
    },
    "93000": {
        "description": "Electrocardiogram (EKG)",
        "medicare_rate": 16.00,
        "category": "Cardiology"
    },
    "85025": {
        "description": "Complete blood count (CBC)",
        "medicare_rate": 8.00,
        "category": "Laboratory"
    },
    "99213": {
        "description": "Office visit - established patient, low complexity",
        "medicare_rate": 76.00,
        "category": "Office Visits"
    },
    "99214": {
        "description": "Office visit - established patient, moderate complexity",
        "medicare_rate": 110.00,
        "category": "Office Visits"
    },
}

def lookup_cpt(code: str) -> dict:
    """
    Look up a CPT code and return its description and Medicare benchmark rate.
    Returns unknown code info if code not found in database.
    """
    code = code.strip()
    if code in CPT_DATABASE:
        return {
            "code": code,
            "found": True,
            "description": CPT_DATABASE[code]["description"],
            "medicare_rate": CPT_DATABASE[code]["medicare_rate"],
            "category": CPT_DATABASE[code]["category"]
        }
    else:
        return {
            "code": code,
            "found": False,
            "description": "Unknown billing code - requires manual review",
            "medicare_rate": None,
            "category": "Unknown"
        }

def get_all_codes() -> list:
    """Return all CPT codes in the database."""
    return list(CPT_DATABASE.keys())