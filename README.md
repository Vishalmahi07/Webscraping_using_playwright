☕ Ratio Coffee Web Scraper
An automated web scraping solution built with Python and Playwright to extract product specifications, machine details, and competitor insights from the Ratio Coffee website.

🚀 Features
Comprehensive Extraction: Captures full machine specifications and product catalogs.

Competitor Analysis: Systematically collects data points relevant to market positioning.

Structured Output: Automatically generates cleaned .json files for immediate data analysis.

Headless Automation: Utilizes Playwright for fast, reliable, and stealthy browser interaction.

Dynamic Content Handling: Efficiently manages JavaScript-rendered elements that traditional scrapers miss.

🛠️ Tech Stack
Language: Python

Automation: Playwright

Data Format: JSON

📂 Project Structure
Bash
web_scraping/
│
├── scrap.py                                 # Main execution logic
├── requirements.txt                         # Project dependencies
├── ratio_machines.json                      # Output: Machine core data
├── ratio_machine_products.json              # Output: Detailed product info
├── ratio_coffee_competitor_analysis.json    # Output: Market insights
└── README.md                                # Project documentation
⚙️ Installation & Setup
1. Clone the Repository
Bash
git clone https://github.com/Vishalmahi07/Webscraping_using_playwright.git
cd Webscraping_using_playwright
2. Set Up Virtual Environment (Recommended)
Bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Initialize Playwright
Bash
playwright install
▶️ Usage
Simply run the main script to trigger the scraping sequence:

Bash
python scrap.py
Upon completion, the script will generate/update the following files in your root directory:

ratio_machines.json

ratio_machine_products.json

ratio_coffee_competitor_analysis.json

🔮 Future Roadmap
[ ] Enhanced Resilience: Implement advanced retry logic and custom error handling.

[ ] Detailed Logging: Add logging module support for real-time execution tracking.

[ ] Database Integration: Move from JSON files to a managed database like PostgreSQL or MongoDB.

[ ] Automation: Add GitHub Actions or Cron jobs for periodic data refreshes.

⚠️ Disclaimer
This project is intended for educational purposes only. Users are responsible for ensuring compliance with the website's robots.txt and Terms of Service. Please scrape responsibly and avoid overloading servers.

Developed by Vishal Gokul S L
