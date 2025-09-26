import requests

BANK_API_URL = "https://fakebankapi.com"  # Replace with real API if available

def check_balance(account_id: int):
    """Check account balance by account ID"""
    resp = requests.get(f"{BANK_API_URL}/accounts/{account_id}/balance")
    if resp.status_code == 200:
        return resp.json()
    return {"error": "Account not found or unable to fetch balance"}

def get_new_offers():
    """Fetch current offers from the bank"""
    resp = requests.get(f"{BANK_API_URL}/offers")
    if resp.status_code == 200:
        return resp.json()
    return {"error": "No offers available at the moment"}

def submit_application(customer_id: int, application_type: str, details: dict):
    """Submit a new application (loan, credit card, etc.)"""
    payload = {
        "customerId": customer_id,
        "applicationType": application_type,
        "details": details
    }
    resp = requests.post(f"{BANK_API_URL}/applications", json=payload)
    if resp.status_code in [200, 201]:
        return resp.json()
    return {"error": "Failed to submit application"}

def general_inquiry(customer_id: int, message: str):
    """Submit a general inquiry or request to the bank"""
    payload = {
        "customerId": customer_id,
        "message": message
    }
    resp = requests.post(f"{BANK_API_URL}/inquiries", json=payload)
    if resp.status_code in [200, 201]:
        return resp.json()
    return {"error": "Failed to submit inquiry"}


# Function map for LLM or routing
FUNCTION_MAP = {
    "check_balance": check_balance,
    "get_new_offers": get_new_offers,
    "submit_application": submit_application,
    "general_inquiry": general_inquiry,
}