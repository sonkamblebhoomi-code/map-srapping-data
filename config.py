"""
Configuration file for contractor scraping
"""

# Scraping settings
DELAY_MIN = 1  # Minimum delay between requests (seconds) - OPTIMIZED
DELAY_MAX = 3  # Maximum delay between requests (seconds) - OPTIMIZED
TIMEOUT = 8   # Page load timeout (seconds) - OPTIMIZED
MAX_RETRIES = 2  # Maximum retry attempts for failed requests

# Categories to scrape - COMPREHENSIVE KEYWORDS
CATEGORIES = [
    # Building & Construction
    "Building Contractors",
    "Construction Companies",
    "Building Construction",
    "Civil Contractors",
    "House Construction",
    "Residential Construction",
    "Commercial Construction",

    # RCC & Structural Work
    "RCC Work Contractors",
    "RCC Construction",
    "Concrete Contractors",
    "Structural Work",
    "Slab Work Contractors",

    # Interior Work
    "Interior Designers",
    "Interior Contractors",
    "Interior Decoration",
    "Interior Work",
    "False Ceiling Work",
    "Modular Kitchen",
    "Furniture Contractors",

    # Exterior Work
    "Exterior Designers",
    "Exterior Work",
    "Facade Work",
    "Elevation Work",
    "External Painting",

    # Painting Work
    "Painting Contractors",
    "Building Painting",
    "House Painting",
    "Interior Painting",
    "Exterior Painting",
    "Waterproofing Contractors",

    # Redevelopment
    "Redevelopment Contractors",
    "Building Redevelopment",
    "Old Building Renovation",
    "Building Reconstruction",
    "Slum Redevelopment",

    # Renovation & Repair
    "Renovation Contractors",
    "Building Renovation",
    "Home Renovation",
    "Repair Work",
    "Maintenance Contractors",

    # Specialized Services
    "Plumbing Contractors",
    "Electrical Contractors",
    "Flooring Contractors",
    "Tiles Work",
    "Marble Work",
    "Carpentry Work",

    # === SOCIETY-SPECIFIC CATEGORIES ===
    # Old Society Work
    "Old Society Renovation",
    "Old Building Contractors",
    "Society Maintenance",
    "Society Repair Work",
    "Housing Society Contractors",
    "Apartment Contractors",
    "Co-operative Housing Society Contractors",

    # Society Redevelopment
    "Society Redevelopment",
    "Old Society Redevelopment",
    "Building Redevelopment for Society",
    "Slum Rehabilitation",
    "Society Reconstruction",

    # Society Services
    "Society Painting Contractors",
    "Society Waterproofing",
    "Society Plumbing Services",
    "Society Electrical Work",
    "Lift Installation for Society",
    "Society Security Systems",

    # === BUILDER & DEVELOPER CATEGORIES ===
    "Builders",
    "Real Estate Developers",
    "Property Developers",
    "Construction Developers",
    "Residential Builders",
    "Commercial Builders",
    "Builders and Developers",
    "Construction and Development",
    "Project Developers",
    "Land Developers",

    # === USER SEARCH CATEGORIES (what people search for) ===
    # When users need work done
    "Need Building Contractor",
    "Looking for Builders",
    "Construction Work Required",
    "Renovation Service Needed",
    "Interior Work Needed",
    "Painting Service Required",
    "RCC Work Needed",
    "Society Work Contractors",
    "Building Repair Services",
    "Home Construction Services"
]

# Alternative search terms for better coverage
CATEGORY_KEYWORDS = {
    "construction": ["builders", "construction companies", "building contractors", "civil work"],
    "rcc": ["rcc work", "concrete work", "structural work", "slab casting"],
    "interior": ["interior design", "interior work", "interior decoration", "interior contractors"],
    "exterior": ["exterior work", "facade work", "elevation design", "external work"],
    "painting": ["painting services", "painters", "painting contractors", "building painting"],
    "redevelopment": ["redevelopment", "reconstruction", "building redevelopment", "renovation"],
    "renovation": ["renovation work", "repair work", "maintenance", "remodeling"]
}

# Search variations for societies, homeowners, and builders
SEARCH_VARIATIONS = [
    # For OLD housing societies (PRIORITY)
    "{category} for old society",
    "{category} for old building",
    "old society {category}",
    "old building {category}",
    "{category} for 30 year old building",
    "{category} for aged society",

    # For housing societies
    "{category} for society",
    "{category} for building",
    "{category} for residential complex",
    "{category} for housing society",
    "{category} for co-op society",
    "society {category}",
    "building {category}",
    "residential {category}",

    # For homeowners
    "{category} for home",
    "{category} for flat",
    "{category} for apartment",
    "{category} for house",
    "home {category}",
    "flat {category}",
    "apartment {category}",

    # For builders/developers
    "{category} for builders",
    "{category} for developers",
    "{category} for projects",
    "builder {category}",
    "developer {category}",
    "construction project {category}",

    # User intent searches
    "need {category}",
    "looking for {category}",
    "require {category}",
    "want {category}",
    "searching {category}",

    # General
    "{category}",
    "{category} services",
    "{category} near me",
    "best {category}",
    "top {category}",
    "reliable {category}",
    "experienced {category}",

    # With location
    "{category} in {location}",
    "{category} {location}",
    "{location} {category}",
]

# Quick categories for faster initial scraping (most commonly searched)
QUICK_CATEGORIES = [
    # General construction
    "Building Contractors",
    "Builders",
    "Construction Companies",

    # Interior & Painting
    "Interior Designers",
    "Painting Contractors",

    # Structural work
    "RCC Work Contractors",

    # Renovation & Redevelopment
    "Renovation Contractors",
    "Redevelopment Contractors",

    # Society-specific (PRIORITY)
    "Old Society Renovation",
    "Society Redevelopment",
    "Housing Society Contractors",
    "Old Building Contractors",

    # Builders
    "Real Estate Developers",
    "Residential Builders"
]

# Society-focused categories (for old society targeting)
SOCIETY_CATEGORIES = [
    "Old Society Renovation",
    "Old Building Contractors",
    "Society Maintenance",
    "Society Repair Work",
    "Housing Society Contractors",
    "Society Redevelopment",
    "Old Society Redevelopment",
    "Society Painting Contractors",
    "Society Waterproofing",
    "Building Redevelopment for Society"
]

# Builder & Developer categories
BUILDER_CATEGORIES = [
    "Builders",
    "Real Estate Developers",
    "Property Developers",
    "Residential Builders",
    "Commercial Builders",
    "Builders and Developers",
    "Construction Developers"
]

# Mumbai and Pune locations to search
LOCATIONS = [
    # === MUMBAI LOCATIONS ===
    # Western Suburbs
    "Andheri East",
    "Andheri West",
    "Bandra East",
    "Bandra West",
    "Borivali East",
    "Borivali West",
    "Goregaon East",
    "Goregaon West",
    "Malad East",
    "Malad West",
    "Kandivali East",
    "Kandivali West",
    "Jogeshwari East",
    "Jogeshwari West",
    "Santacruz East",
    "Santacruz West",
    "Vile Parle East",
    "Vile Parle West",
    "Juhu",
    "Versova",
    "Oshiwara",
    "Lokhandwala",
    "Dahisar East",
    "Dahisar West",

    # Central Mumbai
    "Dadar East",
    "Dadar West",
    "Parel",
    "Lower Parel",
    "Worli",
    "Mahalaxmi",
    "Prabhadevi",
    "Mahim",
    "Matunga East",
    "Matunga West",
    "Wadala",
    "Sion",
    "Mumbai Central",
    "Grant Road",
    "Charni Road",
    "Marine Lines",

    # South Mumbai
    "Churchgate",
    "Fort",
    "Colaba",
    "Cuffe Parade",
    "Nariman Point",
    "Tardeo",
    "Breach Candy",
    "Malabar Hill",
    "Kemps Corner",

    # Eastern Suburbs
    "Chembur",
    "Ghatkopar East",
    "Ghatkopar West",
    "Mulund East",
    "Mulund West",
    "Vikhroli East",
    "Vikhroli West",
    "Bhandup East",
    "Bhandup West",
    "Powai",
    "Chandivali",
    "Sakinaka",
    "Kurla East",
    "Kurla West",
    "Kanjurmarg",
    "Govandi",
    "Mankhurd",
    "Tilak Nagar",
    "Chembur Colony",

    # Extended Mumbai
    "Thane West",
    "Thane East",
    "Navi Mumbai",
    "Vashi",
    "Nerul",
    "Belapur",
    "Kharghar",
    "Panvel",
    "Airoli",
    "Ghansoli",
    "Kopar Khairane",
    "Turbhe",

    # Western Extended
    "Vasai",
    "Virar",
    "Bhayander East",
    "Bhayander West",
    "Mira Road",
    "Naigaon",
    "Nalasopara",

    # === PUNE LOCATIONS ===
    # Central Pune
    "Pune",
    "Shivajinagar",
    "Camp",
    "Koregaon Park",
    "Kalyani Nagar",
    "Viman Nagar",
    "Yerwada",
    "Pune Station",
    "Deccan Gymkhana",
    "Sadashiv Peth",
    "Narayan Peth",
    "Kasba Peth",

    # East Pune
    "Hadapsar",
    "Kharadi",
    "Wagholi",
    "Lohegaon",
    "Mundhwa",
    "Fursungi",
    "Manjri",
    "Keshav Nagar",

    # West Pune
    "Kothrud",
    "Karve Nagar",
    "Warje",
    "Kothrud Depot",
    "Paud Road",
    "Bavdhan",
    "Baner",
    "Aundh",
    "Pashan",
    "Hinjewadi",
    "Wakad",
    "Pimple Saudagar",
    "Pimple Nilakh",

    # North Pune
    "Pimpri",
    "Chinchwad",
    "Akurdi",
    "Nigdi",
    "Bhosari",
    "Sangvi",
    "Pune IT Park",
    "Talawade",

    # South Pune
    "Katraj",
    "Kondhwa",
    "Undri",
    "Dhankawadi",
    "Sinhagad Road",
    "Bibwewadi",
    "NIBM Road",
    "Wanowrie",
    "Salunke Vihar",
    "Mohammadwadi",

    # Pune Extended
    "Pimpri Chinchwad",
    "Talegaon",
    "Chakan",
    "Lonavala",
    "Khandala"
]

# Society-specific locations (old societies hotspots)
OLD_SOCIETY_LOCATIONS = [
    # Mumbai old society areas
    "Dadar", "Matunga", "Sion", "Wadala", "Parel",
    "Bandra", "Khar", "Santacruz", "Vile Parle",
    "Andheri", "Goregaon", "Borivali", "Kandivali",
    "Chembur", "Ghatkopar", "Mulund",

    # Pune old society areas
    "Shivajinagar", "Camp", "Deccan", "Sadashiv Peth",
    "Kothrud", "Karve Nagar", "Pimpri", "Chinchwad"
]

# Excel output settings
OUTPUT_DIR = "output"
EXCEL_FILENAME_PREFIX = "contractors_data"

# Browser settings
HEADLESS_MODE = False  # Set to True to run browser in background
BROWSER = "firefox"  # Options: "firefox" or "chrome"

# User agents for requests
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
]

# Data source URLs
JUSTDIAL_BASE = "https://www.justdial.com"
SULEKHA_BASE = "https://www.sulekha.com"
INDIAMART_BASE = "https://www.indiamart.com"

# Data validation patterns
PHONE_PATTERN = r'\+?91?[-.\s]?[6-9]\d{9}'
EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Logging
LOG_FILE = "scraper.log"
LOG_LEVEL = "INFO"
