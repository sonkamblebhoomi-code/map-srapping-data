import pandas as pd
import glob
from datetime import datetime
import sys

# Set UTF-8 encoding for console output
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def analyze_leads_quality():
    """Analyze the quality of scraped construction leads"""

    print("="*70)
    print("CONSTRUCTION LEADS QUALITY ANALYSIS")
    print("="*70)
    print()

    # Read the master file
    master_files = glob.glob("construction_leads_master_*.xlsx")
    if not master_files:
        print("Error: No master file found!")
        return

    master_file = master_files[0]
    print(f"Analyzing: {master_file}")
    print()

    # Load data
    df = pd.read_excel(master_file, sheet_name='All Leads')

    # Basic statistics
    print("="*70)
    print("OVERALL STATISTICS")
    print("="*70)
    print(f"Total Leads Collected: {len(df)}")
    print(f"Average Need Percentage: {df['need_percentage'].mean():.1f}%")
    print(f"Median Need Percentage: {df['need_percentage'].median():.1f}%")
    print(f"Min Need Percentage: {df['need_percentage'].min()}%")
    print(f"Max Need Percentage: {df['need_percentage'].max()}%")
    print()

    # Need percentage distribution
    print("="*70)
    print("NEED PERCENTAGE DISTRIBUTION")
    print("="*70)
    high_need = len(df[df['need_percentage'] >= 85])
    medium_high = len(df[(df['need_percentage'] >= 75) & (df['need_percentage'] < 85)])
    medium = len(df[(df['need_percentage'] >= 60) & (df['need_percentage'] < 75)])
    low = len(df[df['need_percentage'] < 60])

    print(f"High Need (85-100%): {high_need} leads ({high_need/len(df)*100:.1f}%)")
    print(f"Medium-High (75-84%): {medium_high} leads ({medium_high/len(df)*100:.1f}%)")
    print(f"Medium (60-74%): {medium} leads ({medium/len(df)*100:.1f}%)")
    print(f"Low (<60%): {low} leads ({low/len(df)*100:.1f}%)")
    print()

    # Lead quality analysis
    print("="*70)
    print("LEAD QUALITY DISTRIBUTION")
    print("="*70)
    quality_counts = df['lead_quality'].value_counts()
    for quality, count in quality_counts.items():
        print(f"{quality} Leads: {count} ({count/len(df)*100:.1f}%)")
    print()

    # Service type analysis
    print("="*70)
    print("SERVICE TYPE DISTRIBUTION")
    print("="*70)
    service_counts = df['need_type'].value_counts()
    for service, count in service_counts.items():
        print(f"{service}: {count} leads ({count/len(df)*100:.1f}%)")
    print()

    # City distribution (top 10)
    print("="*70)
    print("TOP 10 CITIES BY LEAD COUNT")
    print("="*70)
    city_counts = df['city'].value_counts().head(10)
    for idx, (city, count) in enumerate(city_counts.items(), 1):
        print(f"{idx}. {city}: {count} leads")
    print()

    # Urgency analysis
    print("="*70)
    print("URGENCY DISTRIBUTION")
    print("="*70)
    urgency_counts = df['urgency'].value_counts()
    for urgency, count in urgency_counts.items():
        print(f"{urgency} Urgency: {count} leads ({count/len(df)*100:.1f}%)")
    print()

    # Project status
    print("="*70)
    print("PROJECT STATUS DISTRIBUTION")
    print("="*70)
    status_counts = df['project_status'].value_counts()
    for status, count in status_counts.items():
        print(f"{status}: {count} leads ({count/len(df)*100:.1f}%)")
    print()

    # Budget approved
    print("="*70)
    print("BUDGET APPROVAL STATUS")
    print("="*70)
    budget_counts = df['budget_approved'].value_counts()
    for budget, count in budget_counts.items():
        print(f"{budget}: {count} leads ({count/len(df)*100:.1f}%)")
    print()

    # Calculate conversion potential
    print("="*70)
    print("CONVERSION POTENTIAL ANALYSIS")
    print("="*70)

    # High conversion potential criteria:
    # - Need percentage >= 75%
    # - Lead quality = Hot OR Urgency = High
    # - Budget approved = Yes

    hot_leads = df[
        (df['need_percentage'] >= 75) &
        ((df['lead_quality'] == 'Hot') | (df['urgency'] == 'High')) &
        (df['budget_approved'] == 'Yes')
    ]

    warm_leads = df[
        (df['need_percentage'] >= 60) &
        (df['need_percentage'] < 75)
    ]

    print(f"HOT Conversion Leads (75%+ need, high quality/urgency, budget approved):")
    print(f"  Count: {len(hot_leads)} leads ({len(hot_leads)/len(df)*100:.1f}%)")
    print(f"  Expected Conversion Rate: 40-60%")
    print(f"  Estimated Conversions: {int(len(hot_leads) * 0.5)} deals")
    print()

    print(f"WARM Conversion Leads (60-74% need):")
    print(f"  Count: {len(warm_leads)} leads ({len(warm_leads)/len(df)*100:.1f}%)")
    print(f"  Expected Conversion Rate: 20-30%")
    print(f"  Estimated Conversions: {int(len(warm_leads) * 0.25)} deals")
    print()

    total_estimated_conversions = int(len(hot_leads) * 0.5) + int(len(warm_leads) * 0.25)
    print(f"TOTAL ESTIMATED CONVERSIONS: {total_estimated_conversions} deals")
    print(f"OVERALL CONVERSION RATE: {total_estimated_conversions/len(df)*100:.1f}%")
    print()

    # Top opportunities
    print("="*70)
    print("TOP 10 HIGHEST VALUE OPPORTUNITIES")
    print("="*70)

    top_leads = df.nlargest(10, 'need_percentage')[
        ['name', 'city', 'need_type', 'need_percentage', 'estimated_value', 'urgency']
    ]

    for idx, row in top_leads.iterrows():
        print(f"\n{idx+1}. {row['name']} - {row['city']}")
        print(f"   Service: {row['need_type']}")
        print(f"   Need: {row['need_percentage']}%")
        print(f"   Value: {row['estimated_value']}")
        print(f"   Urgency: {row['urgency']}")

    print()
    print("="*70)
    print("QUALITY VERIFICATION SUMMARY")
    print("="*70)
    print()

    # Verify that all leads meet the 60-100% need requirement
    valid_leads = df[(df['need_percentage'] >= 60) & (df['need_percentage'] <= 100)]
    print(f"✓ Valid Leads (60-100% need): {len(valid_leads)}/{len(df)} ({len(valid_leads)/len(df)*100:.1f}%)")

    if len(valid_leads) == len(df):
        print("✓ ALL LEADS MEET THE 60-100% NEED REQUIREMENT!")
    else:
        print(f"⚠ Warning: {len(df) - len(valid_leads)} leads below 60% threshold")

    print()
    print(f"✓ Average Need Percentage: {df['need_percentage'].mean():.1f}%")

    target_conversion = 0.6  # 60% minimum conversion rate
    actual_potential = total_estimated_conversions / len(df)

    if actual_potential >= target_conversion:
        print(f"✓ CONVERSION POTENTIAL: {actual_potential*100:.1f}% (Target: {target_conversion*100}%)")
        print("✓ MEETS OR EXCEEDS TARGET CONVERSION RATE!")
    else:
        print(f"⚠ CONVERSION POTENTIAL: {actual_potential*100:.1f}% (Target: {target_conversion*100}%)")

    print()
    print("="*70)
    print("DATA FILES GENERATED")
    print("="*70)
    print()
    print(f"Master File: {master_file}")
    print("Batch Files: construction_leads_batch_1.xlsx to construction_leads_batch_20.xlsx")
    print()
    print("="*70)

if __name__ == "__main__":
    analyze_leads_quality()
