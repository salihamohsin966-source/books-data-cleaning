# Books Data Scraping & Cleaning

A Python web scraping and data cleaning project that collects book data from Books to Scrape, processes the scraped data using Pandas, and exports the cleaned dataset to CSV and Excel formats.

## 🚀 Project Overview

This project demonstrates a complete basic web scraping and data-processing workflow:

Website → Scraping → Raw Data → Pandas Cleaning → Filtering → Sorting → Export

The project was built as a portfolio project to practice practical web scraping and data-processing skills.

## 🌐 Data Source

**Website:** Books to Scrape

The scraper collects data from the website's book listings.

## 📊 Data Collected

The scraper extracts:

- Book Title
- Price
- Rating
- Availability

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas
- OpenPyXL

## 🔄 Project Workflow

### 1. Web Scraping

The website is requested using `Requests` and parsed using `BeautifulSoup4`.

### 2. Raw Data Collection

The scraped data is stored in a Pandas DataFrame and exported as:

`raw_books.csv`

### 3. Data Cleaning

Pandas is used to:

- Remove duplicate records
- Clean price values
- Convert ratings from text to numbers
- Handle missing values
- Clean availability values

### 4. Data Filtering

Books with ratings below 3 are removed from the final dataset.

### 5. Data Sorting

The final dataset is sorted by price from highest to lowest.

### 6. Data Export

The cleaned dataset is exported to:

- `cleaned_books.csv`
- `cleaned_books.xlsx`

## 📁 Project Structure

```text
books-data-cleaning/
│
├── data/
│   └── raw_books.csv
│
├── output/
│   ├── cleaned_books.csv
│   └── cleaned_books.xlsx
│
├── scraping.py
├── clean_books.py
├── requirements.txt
├── README.md
└── .gitignore