```markdown
# 📚 Kitapyurdu Dynamic Web Scraper & Dashboard

A full-stack web application built with Django and Selenium that dynamically scrapes book search results from Kitapyurdu, stores the extracted data in a relational database, and provides analytical views along with Excel export capabilities.

---

## 🚀 Key Features

* **Automated Web Scraping:** Uses Selenium WebDriver with dynamic pagination and DOM parsing to collect book titles, authors, publishers, rank numbers, and prices.
* **Database Aggregation:** Persists scraped search results dynamically into SQLite using Django ORM to avoid repetitive network calls.
* **Excel Export Functionality:** Generates formatted `.xlsx` spreadsheet reports for specific search queries using openpyxl.
* **Interactive Dashboard:** Responsive dark-mode dashboard styled with Bootstrap 5 and Bootswatch (Lux theme) for inspecting query details.

---

## 🛠 Tech Stack

* **Backend Framework:** Django 5.x
* **Scraping Engine:** Selenium WebDriver, ChromeDriverManager
* **Data Processing & Export:** openpyxl
* **Frontend:** Bootstrap 5, Bootswatch (Lux)
* **Database:** SQLite3

---

## 💻 Local Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/django-web-scraper.git](https://github.com/YOUR_USERNAME/django-web-scraper.git)
cd django-web-scraper

```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv

```

#### Windows

```bash
.\venv\Scripts\activate

```

#### macOS / Linux

```bash
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Run Database Migrations

```bash
python manage.py migrate

```

### 5. Launch Development Server

```bash
python manage.py runserver

```

---

## 🌐 Usage

Open http://127.0.0.1:8000/ in your browser to access the dashboard.
