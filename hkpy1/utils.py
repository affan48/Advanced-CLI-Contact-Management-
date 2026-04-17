import re

def validate_required_field(value: str, field_name: str) -> str:
    """Check if the string is empty."""
    value = value.strip()
    if not value:
        raise ValueError(f"{field_name} cannot be empty.")
    return value

def validate_phone(phone: str) -> str:
    """Basic validation for a phone number."""
    phone = phone.strip()
    if not phone:
        raise ValueError("Phone cannot be empty.")
    
    # Allows digits, spaces, hyphens, plus signs, and parentheses
    pattern = r'^[\+\d\-\s\(\)]+$'
    if not re.match(pattern, phone):
        raise ValueError("Invalid phone number format. Use only numbers, spaces, -, () or +.")
    return phone

def validate_email(email: str) -> str:
    """Basic validation for an email address."""
    email = email.strip()
    if not email:
        raise ValueError("Email cannot be empty.")
    
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(pattern, email):
        raise ValueError("Invalid email address format. Expected format: example@domain.com")
    return email
