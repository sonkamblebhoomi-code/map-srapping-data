"""
Main Contractor Scraper
Complete solution for scraping contractor data from multiple sources

Usage:
    python main.py
"""
import sys
import time
from datetime import datetime
from config import CATEGORIES, LOCATIONS, HEADLESS_MODE
from scraper_justdial import scrape_justdial
from scraper_google import scrape_google
from excel_exporter import export_to_excel, export_summary_report
from data_cleaner import remove_duplicates, merge_duplicate_entries


def print_banner():
    """Print application banner"""
    print("=" * 60)
    print(" " * 10 + "CONTRACTOR DATA SCRAPER")
    print(" " * 15 + "v1.0")
    print("=" * 60)
    print()


def get_user_choice(prompt, options):
    """Get user choice from options"""
    print(f"\n{prompt}")
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")

    while True:
        try:
            choice = input("\nEnter choice (number): ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= len(options):
                return choice_num - 1
            print(f"Please enter a number between 1 and {len(options)}")
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user")
            sys.exit(0)


def get_yes_no(prompt):
    """Get yes/no response from user"""
    while True:
        try:
            response = input(f"\n{prompt} (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            print("Please enter 'y' or 'n'")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user")
            sys.exit(0)


def select_categories():
    """Let user select categories to scrape"""
    print("\n" + "=" * 60)
    print("SELECT CATEGORIES")
    print("=" * 60)

    print("\nAvailable categories:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"  {i}. {category}")

    if get_yes_no("Scrape all categories?"):
        return CATEGORIES.copy()

    selected = []
    print("\nEnter category numbers (comma-separated, e.g., 1,3,5):")
    try:
        choices = input("Categories: ").strip().split(',')
        for choice in choices:
            idx = int(choice.strip()) - 1
            if 0 <= idx < len(CATEGORIES):
                selected.append(CATEGORIES[idx])
    except:
        print("Invalid input, using all categories")
        return CATEGORIES.copy()

    return selected if selected else CATEGORIES.copy()


def select_locations():
    """Let user select locations to scrape"""
    print("\n" + "=" * 60)
    print("SELECT LOCATIONS")
    print("=" * 60)

    print(f"\n{len(LOCATIONS)} locations available")

    if get_yes_no("Scrape all locations?"):
        return LOCATIONS.copy()

    # Show popular locations
    popular = LOCATIONS[:20]
    print("\nPopular locations:")
    for i, location in enumerate(popular, 1):
        print(f"  {i}. {location}")

    if get_yes_no("\nUse only popular locations (first 20)?"):
        return popular

    print("\nEnter location numbers (comma-separated):")
    print("(Refer to config.py for full list with numbers)")
    try:
        choices = input("Locations: ").strip().split(',')
        selected = []
        for choice in choices:
            idx = int(choice.strip()) - 1
            if 0 <= idx < len(LOCATIONS):
                selected.append(LOCATIONS[idx])
        return selected if selected else popular
    except:
        print("Invalid input, using popular locations")
        return popular


def select_sources():
    """Let user select data sources"""
    print("\n" + "=" * 60)
    print("SELECT DATA SOURCES")
    print("=" * 60)

    sources = {
        'justdial': 'Justdial (Recommended - High quality data)',
        'google': 'Google Search (Good coverage)',
        'both': 'Both sources (Maximum data)'
    }

    print("\nAvailable sources:")
    for i, (key, desc) in enumerate(sources.items(), 1):
        print(f"  {i}. {desc}")

    choice = get_user_choice("Select source:", list(sources.values()))
    return list(sources.keys())[choice]


def configure_scraping():
    """Configure scraping parameters"""
    print("\n" + "=" * 60)
    print("SCRAPING CONFIGURATION")
    print("=" * 60)

    config = {
        'categories': select_categories(),
        'locations': select_locations(),
        'source': select_sources(),
        'max_results_per_search': 50
    }

    # Get max results
    print("\n" + "-" * 60)
    print(f"Maximum results per category-location combination:")
    print(f"  Default: 50 (recommended)")
    print(f"  Note: More results = longer time")

    if get_yes_no("Change max results?"):
        try:
            max_results = int(input("Enter max results (10-100): ").strip())
            config['max_results_per_search'] = max(10, min(100, max_results))
        except:
            print("Using default: 50")

    return config


def display_summary(config):
    """Display scraping summary"""
    print("\n" + "=" * 60)
    print("SCRAPING SUMMARY")
    print("=" * 60)

    print(f"\nCategories ({len(config['categories'])}):")
    for cat in config['categories']:
        print(f"  • {cat}")

    print(f"\nLocations ({len(config['locations'])}):")
    for loc in config['locations'][:5]:
        print(f"  • {loc}")
    if len(config['locations']) > 5:
        print(f"  ... and {len(config['locations']) - 5} more")

    print(f"\nSource: {config['source']}")
    print(f"Max results per search: {config['max_results_per_search']}")

    total_searches = len(config['categories']) * len(config['locations'])
    if config['source'] == 'both':
        total_searches *= 2

    print(f"\nTotal searches: {total_searches}")

    # Estimate time
    avg_time_per_search = 30  # seconds
    estimated_minutes = (total_searches * avg_time_per_search) / 60

    print(f"Estimated time: {estimated_minutes:.0f} minutes")
    print(f"Expected data: {total_searches * 10} - {total_searches * 30} contractors")

    print("\n" + "=" * 60)


def run_scraping(config):
    """Run the scraping process"""
    all_contractors = []

    print("\n" + "=" * 60)
    print("STARTING SCRAPING")
    print("=" * 60)
    print(f"\nStart time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\nThis may take a while. Please don't close the window.")
    print("You can monitor progress below...\n")

    start_time = time.time()

    try:
        # Scrape from Justdial
        if config['source'] in ['justdial', 'both']:
            print("\n" + "-" * 60)
            print("SCRAPING JUSTDIAL")
            print("-" * 60)

            justdial_data = scrape_justdial(
                categories=config['categories'],
                locations=config['locations'],
                max_results_per_search=config['max_results_per_search'],
                headless=HEADLESS_MODE
            )
            all_contractors.extend(justdial_data)

        # Scrape from Google
        if config['source'] in ['google', 'both']:
            print("\n" + "-" * 60)
            print("SCRAPING GOOGLE")
            print("-" * 60)

            google_data = scrape_google(
                categories=config['categories'],
                locations=config['locations'],
                max_results_per_search=config['max_results_per_search'],
                headless=HEADLESS_MODE
            )
            all_contractors.extend(google_data)

    except KeyboardInterrupt:
        print("\n\nScraping interrupted by user")
        if not all_contractors:
            print("No data collected")
            return None

    except Exception as e:
        print(f"\n\nError during scraping: {e}")
        if not all_contractors:
            return None

    end_time = time.time()
    duration = (end_time - start_time) / 60

    print("\n" + "=" * 60)
    print("SCRAPING COMPLETED")
    print("=" * 60)
    print(f"\nEnd time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Duration: {duration:.1f} minutes")
    print(f"Raw data collected: {len(all_contractors)} entries")

    return all_contractors


def process_and_export(contractors):
    """Process and export contractor data"""
    if not contractors:
        print("\nNo data to export")
        return None

    print("\n" + "=" * 60)
    print("PROCESSING DATA")
    print("=" * 60)

    # Remove duplicates
    print("\nRemoving duplicates...")
    contractors = remove_duplicates(contractors)
    print(f"After removing duplicates: {len(contractors)} entries")

    # Merge duplicate entries
    print("Merging duplicate phone numbers...")
    contractors = merge_duplicate_entries(contractors)
    print(f"After merging: {len(contractors)} unique contractors")

    # Export to Excel
    print("\n" + "=" * 60)
    print("EXPORTING TO EXCEL")
    print("=" * 60)

    filepath = export_to_excel(contractors)

    if filepath:
        # Add summary report
        export_summary_report(contractors, filepath)

        print("\n" + "=" * 60)
        print("SUCCESS!")
        print("=" * 60)
        print(f"\n[OK] Data exported to: {filepath}")
        print(f"[OK] Total contractors: {len(contractors)}")
        print(f"\nYou can now open the Excel file to view the data.")
        print("=" * 60)

        return filepath

    return None


def main():
    """Main function"""
    try:
        # Print banner
        print_banner()

        # Welcome message
        print("Welcome to the Contractor Data Scraper!")
        print("\nThis tool will help you collect contractor data from online sources.")
        print("You'll be able to export the data to Excel when done.")

        if not get_yes_no("\nReady to start?"):
            print("Goodbye!")
            return

        # Configure scraping
        config = configure_scraping()

        # Display summary
        display_summary(config)

        if not get_yes_no("\nProceed with scraping?"):
            print("Scraping cancelled")
            return

        # Run scraping
        contractors = run_scraping(config)

        if not contractors:
            print("\nNo data collected. Exiting.")
            return

        # Process and export
        filepath = process_and_export(contractors)

        if filepath:
            print("\n\nThank you for using the Contractor Data Scraper!")
        else:
            print("\n\nFailed to export data")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user. Goodbye!")
    except Exception as e:
        print(f"\n\nAn error occurred: {e}")
        print("Please check the configuration and try again.")


if __name__ == "__main__":
    main()
