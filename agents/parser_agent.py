import anthropic
import json
from tools.cpt_lookup import lookup_cpt
from data.mock_bill import MOCK_BILL

def run_parser_agent():
    """
    Agent 1: Parsing Agent
    - Reads the medical bill
    - Decodes every CPT code into plain English
    - Flags duplicate charges
    - Returns structured list of decoded line items
    Uses the ReAct pattern: Reason -> Act (lookup) -> Observe -> Repeat
    """
    client = anthropic.Anthropic()

    print("\n" + "="*60)
    print("AGENT 1: PARSING AGENT - Reading your medical bill...")
    print("="*60)

    # Step 1 - decode every line item using CPT lookup tool
    decoded_items = []
    seen_codes = {}

    for item in MOCK_BILL["line_items"]:
        cpt_info = lookup_cpt(item["cpt_code"])
        
        # detect duplicates
        is_duplicate = item["cpt_code"] in seen_codes
        if not is_duplicate:
            seen_codes[item["cpt_code"]] = 1
        else:
            seen_codes[item["cpt_code"]] += 1

        decoded_items.append({
            "cpt_code": item["cpt_code"],
            "plain_english": cpt_info["description"],
            "category": cpt_info["category"],
            "amount_charged": item["amount"],
            "medicare_rate": cpt_info["medicare_rate"],
            "is_duplicate": is_duplicate,
            "duplicate_count": seen_codes[item["cpt_code"]]
        })

    # Step 2 - ask Claude to summarize and reason about the bill
    bill_summary = json.dumps({
        "patient": MOCK_BILL["patient_name"],
        "hospital": MOCK_BILL["hospital"],
        "date": MOCK_BILL["date"],
        "total_charged": MOCK_BILL["total_charged"],
        "decoded_items": decoded_items
    }, indent=2)

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"""You are Agent 1 of NemesisAI, a medical bill parsing agent.
                
You have decoded the following medical bill line items usi