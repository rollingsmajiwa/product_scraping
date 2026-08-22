# Price Scraping & Currency Converter
## Project Brief
The Price Scraping & Currency Converter is an automated web scraping tool built with Python. It extracts products and pricing details from e-commerce sites, dynamically fetches live exchange rates via an external API, and exports the converted pricing data into structured JSON and Excel formats.

## Business Rationale
In international e-commerce and market research, real time data extraction and monitoring are critical. This project addresses two primary business needs:

***Real-Time Data Normalization:*** Automatically converts local listings (KES) into foreign currency (GBP) using up-to-date central bank rates.

***Structured Data Export:*** Converts unstructured web elements into clean, persistent datasets (JSON and Excel) ready for downstream business analysis or application integration.

## Technologies used
Python 3: Core programming language for logic and workflow execution.

BeautifulSoup4: HTML parsing and extraction of DOM elements.

Requests: HTTP library for executing web requests and interacting with API endpoints.

Pandas & OpenPyXL: Data manipulation and export to .xlsx spreadsheets.

ExchangeRate-API: External service used to fetch real-time conversion factors.

## Key features
Dynamic Web Extraction: Targets CSS selectors (article.prd) to harvest titles and raw pricing strings automatically.

String Cleaning: Strips unwanted currency symbols (£) and formats raw text into parseable numerical values (float).

Live Exchange Rate Fetching: Retrieves current mid-market conversion rates through structured API requests.

Multi-Format Storage: Exports complete datasets simultaneously into cleaned_product_list.json and jumia-product.xlsx.

## Output formats
The application exports data into two primary structures:

JSON Structure: Ideal for web apps, APIs, and persistent database storage.

Excel Format: Designed for business analysis, reporting, and direct spreadsheet access.

## Git workflow
Fork the Repository: Create your own copy of the project to work on.

Create a Feature Branch:

```Bash
git checkout -b feature/YourFeatureName
```
Commit Your Changes:

Push to branch:


```Bash
git push origin feature/YourFeatureName
```
Open a Pull Request (PR): Describe your changes clearly and link related issues.


## Set up instructions
***Clone this repository on your local machine:***

```Bash
git clone https://github.com/rollingsmajiwa/product_scraping.git
cd product_scraping
```
***Create and activate a virtual environment, then install dependencies:***

```Bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows: .venv\Scripts\activate
pip freeze > requirements.txt
```
***Run the main script:***

```Bash
python product_scraping.py
```


## Author
Rollings Majiwa

GitHub: [https://github.com/rollingsmajiwa](https://github.com/rollingsmajiwa)

Email: [rollingsmajiwa@gmail.com](rollingsmajiwa@gmail.com)

### Get started
Interested in the code behind Price Scraping & Currency Converter? You can reach me directly via my profile or open an issue for collaboration. Visit my Github profile