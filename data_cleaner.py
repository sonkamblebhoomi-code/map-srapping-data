"""
Data cleaning and validation utilities
"""
import re
import pandas as pd
from config import PHONE_PATTERN, EMAIL_PATTERN


def clean_phone_number(phone):
    """
    Clean and validate phone number
    Returns standardized phone number or None if invalid
    """
    if not phone:
        return None

    # Remove all non-numeric characters except +
    phone = re.sub(r'[^\d+]', '', str(phone))

    # Remove country code if present
    phone = re.sub(r'^\+?91', '', phone)

    # Check if it's a valid 10-digit Indian phone number
    if len(phone) == 10 and phone[0] in '6789':
        return phone

    return None


def validate_email(email):
    """
    Validate email address format
    Returns cleaned email or None if invalid
    """
    if not email:
        return None

    email = str(email).strip().lower()

    # Check for valid email pattern
    if re.match(EMAIL_PATTERN, email):
        # Filter out obvious spam/invalid emails
        spam_keywords = ['noreply', 'no-reply', 'example.com', 'test.com', 'dummy']
        if not any(keyword in email for keyword in spam_keywords):
            return email

    return None


def clean_text(text):
    """
    Clean text by removing extra spaces and special characters
    """
    if not text:
        return None

    text = str(text).strip()
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^\w\s.,&()-]', '', text)

    return text if text else None


def extract_phone_numbers(text):
    """
    Extract all phone numbers from text
    Returns list of valid phone numbers
    """
    if not text:
        return []

    phones = []
    # Find all potential phone numbers
    matches = re.findall(PHONE_PATTERN, str(text))

    for match in matches:
        cleaned = clean_phone_number(match)
        if cleaned and cleaned not in phones:
            phones.append(cleaned)

    return phones


def extract_emails(text):
    """
    Extract all email addresses from text
    Returns list of valid emails
    """
    if not text:
        return []

    emails = []
    # Find all potential email addresses
    matches = re.findall(EMAIL_PATTERN, str(text))

    for match in matches:
        validated = validate_email(match)
        if validated and validated not in emails:
            emails.append(validated)

    return emails


def remove_duplicates(data_list):
    """
    Remove duplicate entries based on phone number or email
    Keeps the first occurrence
    """
    if not data_list:
        return []

    df = pd.DataFrame(data_list)

    # Remove duplicates based on phone and email
    if 'phone' in df.columns and 'email' in df.columns:
        df = df.drop_duplicates(subset=['phone'], keep='first')
        df = df.drop_duplicates(subset=['email'], keep='first')

    return df.to_dict('records')


def validate_contractor_data(data):
    """
    Validate contractor data entry
    Returns cleaned data dictionary or None if invalid
    """
    if not data:
        return None

    cleaned = {}

    # Clean name (required)
    cleaned['name'] = clean_text(data.get('name'))
    if not cleaned['name']:
        return None

    # Clean and validate phone (required)
    phone = data.get('phone')
    if isinstance(phone, list):
        phone = phone[0] if phone else None
    cleaned['phone'] = clean_phone_number(phone)
    if not cleaned['phone']:
        return None

    # Clean and validate email (optional but preferred)
    email = data.get('email')
    if isinstance(email, list):
        email = email[0] if email else None
    cleaned['email'] = validate_email(email)

    # Clean other fields
    cleaned['address'] = clean_text(data.get('address'))
    cleaned['website'] = clean_text(data.get('website'))
    cleaned['category'] = clean_text(data.get('category'))
    cleaned['location'] = clean_text(data.get('location'))
    cleaned['source'] = clean_text(data.get('source'))
    cleaned['alternate_phone'] = clean_phone_number(data.get('alternate_phone'))

    return cleaned


def merge_duplicate_entries(data_list):
    """
    Merge entries with same phone number, combining their information
    """
    if not data_list:
        return []

    # Create dictionary with phone as key
    merged = {}

    for entry in data_list:
        phone = entry.get('phone')
        if not phone:
            continue

        if phone not in merged:
            merged[phone] = entry.copy()
        else:
            # Merge data - prefer non-empty values
            existing = merged[phone]
            for key, value in entry.items():
                if value and not existing.get(key):
                    existing[key] = value

    return list(merged.values())


def clean_dataframe(df):
    """
    Clean entire DataFrame
    """
    if df.empty:
        return df

    # Remove rows with missing critical data
    df = df.dropna(subset=['name', 'phone'])

    # Clean all text columns
    text_columns = ['name', 'address', 'website', 'category', 'location', 'source']
    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].apply(clean_text)

    # Clean phone numbers
    if 'phone' in df.columns:
        df['phone'] = df['phone'].apply(clean_phone_number)
    if 'alternate_phone' in df.columns:
        df['alternate_phone'] = df['alternate_phone'].apply(clean_phone_number)

    # Clean emails
    if 'email' in df.columns:
        df['email'] = df['email'].apply(validate_email)

    # Remove duplicates
    df = df.drop_duplicates(subset=['phone'], keep='first')

    # Remove rows where phone is None after cleaning
    df = df.dropna(subset=['phone'])

    return df


def format_phone_display(phone):
    """
    Format phone number for display (e.g., 9876543210 -> 98765-43210)
    """
    if not phone or len(phone) != 10:
        return phone

    return f"{phone[:5]}-{phone[5:]}"


def get_data_quality_score(data):
    """
    Calculate data quality score (0-100)
    """
    score = 0
    weights = {
        'name': 20,
        'phone': 30,
        'email': 20,
        'address': 15,
        'website': 10,
        'category': 5
    }

    for field, weight in weights.items():
        if data.get(field):
            score += weight

    return score


if __name__ == "__main__":
    # Test the functions
    test_data = {
        'name': '  ABC  Builders   Pvt Ltd  ',
        'phone': '+91-98765-43210',
        'email': 'Contact@ABCbuilders.COM',
        'address': '123, Main Road, Andheri',
        'category': 'Building Contractors',
        'location': 'Andheri',
        'source': 'Justdial'
    }

    print("Original:", test_data)
    cleaned = validate_contractor_data(test_data)
    print("\nCleaned:", cleaned)
    print("\nQuality Score:", get_data_quality_score(cleaned))
