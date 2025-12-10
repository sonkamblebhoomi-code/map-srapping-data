"""
Excel export functionality with formatting
"""
import pandas as pd
from datetime import datetime
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from config import OUTPUT_DIR, EXCEL_FILENAME_PREFIX
from data_cleaner import clean_dataframe, format_phone_display


def create_output_directory():
    """Create output directory if it doesn't exist"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)


def generate_filename():
    """Generate filename with timestamp"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    return f"{EXCEL_FILENAME_PREFIX}_{timestamp}.xlsx"


def export_to_excel(data_list, filename=None):
    """
    Export contractor data to Excel with formatting

    Args:
        data_list: List of dictionaries containing contractor data
        filename: Optional custom filename

    Returns:
        Path to created Excel file
    """
    if not data_list:
        print("No data to export")
        return None

    # Create output directory
    create_output_directory()

    # Generate filename if not provided
    if not filename:
        filename = generate_filename()

    filepath = os.path.join(OUTPUT_DIR, filename)

    # Create DataFrame
    df = pd.DataFrame(data_list)

    # Clean the data
    df = clean_dataframe(df)

    if df.empty:
        print("No valid data after cleaning")
        return None

    # Reorder columns
    column_order = [
        'name', 'phone', 'alternate_phone', 'email',
        'address', 'website', 'category', 'location',
        'source', 'date_scraped'
    ]

    # Add date if not present
    if 'date_scraped' not in df.columns:
        df['date_scraped'] = datetime.now().strftime('%Y-%m-%d')

    # Reorder columns (only include existing columns)
    available_columns = [col for col in column_order if col in df.columns]
    df = df[available_columns]

    # Rename columns for display
    df.columns = [col.replace('_', ' ').title() for col in df.columns]

    # Add serial number
    df.insert(0, 'Sr No', range(1, len(df) + 1))

    # Create Excel writer
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        # Write SIMPLE sheet first - ONLY Name, Phone, Email
        simple_columns = ['Sr No', 'Name', 'Phone', 'Email']
        simple_df = df[[col for col in simple_columns if col in df.columns]].copy()
        simple_df.to_excel(writer, sheet_name='Simple List (Name-Phone-Email)', index=False)

        # Write main sheet with all data
        df.to_excel(writer, sheet_name='All Contractors', index=False)

        # Create separate sheets by category
        if 'Category' in df.columns:
            for category in df['Category'].unique():
                if pd.notna(category):
                    category_df = df[df['Category'] == category].copy()
                    category_df['Sr No'] = range(1, len(category_df) + 1)
                    sheet_name = str(category)[:30]  # Excel sheet name limit
                    category_df.to_excel(writer, sheet_name=sheet_name, index=False)

        # Create separate sheets by location
        if 'Location' in df.columns:
            for location in df['Location'].unique():
                if pd.notna(location):
                    location_df = df[df['Location'] == location].copy()
                    if len(location_df) >= 5:  # Only create sheet if enough data
                        location_df['Sr No'] = range(1, len(location_df) + 1)
                        sheet_name = f"Loc_{str(location)[:25]}"
                        location_df.to_excel(writer, sheet_name=sheet_name, index=False)

    # Format the Excel file
    format_excel(filepath)

    print(f"\n[OK] Data exported successfully to: {filepath}")
    print(f"[OK] Total records: {len(df)}")

    return filepath


def format_excel(filepath):
    """
    Apply formatting to Excel file
    """
    workbook = load_workbook(filepath)

    # Define styles
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    cell_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    for sheet_name in workbook.sheetnames:
        sheet = workbook[sheet_name]

        # Format header row
        for cell in sheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = cell_border

        # Auto-adjust column widths and apply borders
        for column in sheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                cell.border = cell_border
                cell.alignment = Alignment(vertical='top', wrap_text=True)

                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass

            adjusted_width = min(max_length + 2, 50)
            sheet.column_dimensions[column_letter].width = adjusted_width

        # Freeze header row
        sheet.freeze_panes = 'A2'

    workbook.save(filepath)


def export_summary_report(data_list, filepath):
    """
    Export summary report with statistics
    """
    if not data_list:
        return

    df = pd.DataFrame(data_list)

    summary = {
        'Metric': [
            'Total Contractors',
            'With Email',
            'With Alternate Phone',
            'With Website',
            'Unique Categories',
            'Unique Locations',
            'Average Data Quality'
        ],
        'Count': [
            len(df),
            df['email'].notna().sum() if 'email' in df.columns else 0,
            df['alternate_phone'].notna().sum() if 'alternate_phone' in df.columns else 0,
            df['website'].notna().sum() if 'website' in df.columns else 0,
            df['category'].nunique() if 'category' in df.columns else 0,
            df['location'].nunique() if 'location' in df.columns else 0,
            'N/A'
        ]
    }

    summary_df = pd.DataFrame(summary)

    # Append summary to existing Excel file
    with pd.ExcelWriter(filepath, engine='openpyxl', mode='a') as writer:
        summary_df.to_excel(writer, sheet_name='Summary', index=False)

    print("[OK] Summary report added")


def create_sample_excel():
    """Create a sample Excel file for testing"""
    sample_data = [
        {
            'name': 'ABC Builders Pvt Ltd',
            'phone': '9876543210',
            'email': 'abc@builders.com',
            'address': '123, Main Road, Andheri West, Mumbai',
            'website': 'www.abcbuilders.com',
            'category': 'Building Contractors',
            'location': 'Andheri',
            'source': 'Justdial'
        },
        {
            'name': 'XYZ Construction Co',
            'phone': '9876543211',
            'alternate_phone': '9876543212',
            'email': 'info@xyzconstruction.com',
            'address': '456, Link Road, Bandra West, Mumbai',
            'category': 'RCC Work Contractors',
            'location': 'Bandra West',
            'source': 'Sulekha'
        },
        {
            'name': 'PQR Interiors',
            'phone': '9876543213',
            'email': 'contact@pqrinteriors.com',
            'address': '789, SV Road, Borivali, Mumbai',
            'website': 'www.pqrinteriors.com',
            'category': 'Interior Designers',
            'location': 'Borivali',
            'source': 'IndiaMART'
        }
    ]

    return export_to_excel(sample_data, 'sample_contractors.xlsx')


if __name__ == "__main__":
    # Test the export functionality
    print("Creating sample Excel file...")
    filepath = create_sample_excel()
    if filepath:
        print(f"\nSample file created: {filepath}")
        print("\nYou can open this file to see the expected format.")
