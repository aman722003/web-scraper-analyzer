# Web Scraper & Analytics Dashboard

A professional Python-based web scraping and analytics platform that collects quotes data from websites, processes it into structured datasets, performs analytics, generates visualizations, and displays results through an interactive Flask dashboard.

---

## Features

* Multi-page web scraping
* Structured data extraction
* CSV data pipeline
* Logging system
* Retry handling
* Request throttling
* Rotating user agents
* Data analytics with Pandas
* Data visualization with Matplotlib
* Interactive Flask dashboard
* Search and filter system

---

## Tech Stack

### Backend

* Python
* Flask

### Web Scraping

* Requests
* BeautifulSoup

### Data Processing

* Pandas

### Visualization

* Matplotlib

### Other

* Logging
* CSV
* Sessions & Retry System

---

## Project Structure

```bash
web-scraper-analyzer/
│
├── scraper/
│   ├── scraper.py
│   ├── parser.py
│   └── utils.py
│
├── analyzer/
│   ├── analyzer.py
│   └── visualization.py
│
├── templates/
│   └── index.html
│
├── static/
│
├── data/
│   └── raw/
│       └── quotes.csv
│
├── visualizations/
│
├── logs/
│   └── scraper.log
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <your-github-repo-url>
```

Move into the project folder:

```bash
cd web-scraper-analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run Scraper

```bash
python scraper/scraper.py
```

---

## Run Analytics

```bash
python analyzer/analyzer.py
```

---

## Run Visualization

```bash
python analyzer/visualization.py
```

---

## Run Flask Dashboard

```bash
python app.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

## Screenshots

Add screenshots here:

* Dashboard UI
* Graphs
* Analytics output

---

## Future Improvements

* Database integration
* Async scraping
* Docker deployment
* Cloud hosting
* Real-time analytics
* API integration

---

## Author

Aman Singh

# web-scraper-analyzer
Full-stack data analytics platform featuring scalable web scraping, visualization, interactive dashboarding, and structured data pipelines using Python and Flask.
