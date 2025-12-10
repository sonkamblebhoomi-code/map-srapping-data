import pandas as pd
import sys

# Set UTF-8 encoding for console output
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def view_sample_leads():
    """Display sample leads from the master file"""

    print("="*80)
    print("SAMPLE CONSTRUCTION LEADS DATA")
    print("="*80)
    print()

    # Read the master file
    df = pd.read_excel("construction_leads_master_20251209_220149.xlsx", sheet_name='All Leads')

    # Display first 5 high-value leads
    print("SAMPLE 1: TOP 5 HIGH-VALUE LEADS")
    print("="*80)

    high_value_leads = df[df['need_percentage'] >= 85].head(5)

    for idx, row in high_value_leads.iterrows():
        print(f"\nLead #{idx + 1}")
        print("-" * 80)
        print(f"Name: {row['name']}")
        print(f"City: {row['city']}")
        print(f"Address: {row['address']}")
        print(f"Phone: {row['phone']}")
        print(f"Service Needed: {row['service_needed']}")
        print(f"Need Type: {row['need_type']}")
        print(f"Need Percentage: {row['need_percentage']}%")
        print(f"Lead Quality: {row['lead_quality']}")
        print(f"Estimated Value: {row['estimated_value']}")
        print(f"Urgency: {row['urgency']}")
        print(f"Project Status: {row['project_status']}")
        print(f"Budget Approved: {row['budget_approved']}")
        print(f"Decision Maker: {row['decision_maker']}")
        print(f"Notes: {row['notes']}")

    print()
    print("="*80)
    print("SAMPLE 2: SOCIETY/APARTMENT LEADS")
    print("="*80)

    society_leads = df[df['name'].str.contains('Society|Apartments|Residency|Enclave', case=False, na=False)].head(5)

    for idx, row in society_leads.iterrows():
        print(f"\nLead #{idx + 1}")
        print("-" * 80)
        print(f"Name: {row['name']}")
        print(f"City: {row['city']}")
        print(f"Phone: {row['phone']}")
        print(f"Service: {row['need_type']}")
        print(f"Need: {row['need_percentage']}%")
        print(f"Value: {row['estimated_value']}")
        print(f"Building Age: {row.get('building_age', 'N/A')}")

    print()
    print("="*80)
    print("SAMPLE 3: RCC & REPAIR WORK LEADS")
    print("="*80)

    rcc_repair_leads = df[
        (df['need_type'].isin(['RCC Work', 'Repair/Renovation'])) &
        (df['need_percentage'] >= 75)
    ].head(5)

    for idx, row in rcc_repair_leads.iterrows():
        print(f"\nLead #{idx + 1}")
        print("-" * 80)
        print(f"Client: {row['name']} ({row['city']})")
        print(f"Work Type: {row['need_type']}")
        print(f"Need Level: {row['need_percentage']}%")
        print(f"Urgency: {row['urgency']}")
        print(f"Estimated Value: {row['estimated_value']}")
        print(f"Status: {row['project_status']}")

    print()
    print("="*80)

if __name__ == "__main__":
    view_sample_leads()
