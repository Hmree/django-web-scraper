from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

from .models import ScrapedBook 

def scrape_kitapyurdu(search_query):
    """
    Automated web scraper using Selenium to collect book data dynamically
    from Kitapyurdu and save results into the Django database.
    """
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        driver.get("https://www.kitapyurdu.com/")

        # 1. Perform Search Query
        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "search-input"))
        )
        search_box.send_keys(search_query)
        search_box.send_keys(Keys.ENTER)

        # 2. Adjust Pagination Limit to 100 Products
        try:
            limit_element = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.NAME, "limit"))
            )
            select_box = Select(limit_element)
            select_box.select_by_value("100")
            time.sleep(3)
        except:
            pass # Skip if limit selector is not present

        # Flush previous query records to maintain database consistency
        ScrapedBook.objects.filter(search_query=search_query).delete()

        rank = 1
        current_page = 1

        # 3. Pagination & Extraction Loop
        while True:
            print(f"Scraping page {current_page}...")

            # Validate product element presence
            try:
                WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "ky-product"))
                )
                product_cards = driver.find_elements(By.CLASS_NAME, "ky-product")
            except:
                product_cards = []

            # Exit loop if no products are found
            if not product_cards:
                print("⚠️ No items found for this query or reached the end of results.")
                break

            # Parse and save items into database
            for card in product_cards:
                try:
                    title = card.find_element(By.CLASS_NAME, "text-gray-900").text.strip()
                    try:
                        price = card.find_element(By.CLASS_NAME, "ky-product-sell-price").text.strip()
                    except:
                        price = "Out of Stock"

                    if title and price:
                        ScrapedBook.objects.create(
                            search_query=search_query,
                            rank_number=rank,
                            book_title=title,
                            price=price
                        )
                        rank += 1
                except:
                    continue

            # 4. JavaScript Click Navigation for Next Page
            next_page_number = current_page + 1
            try:
                next_button = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, f"#list-pagination a[href*='page={next_page_number}']"))
                )
                driver.execute_script("arguments[0].click();", next_button)  
                current_page += 1
                time.sleep(3)

            except Exception as exc:
                if "NoSuchElementException" in str(type(exc)) or "TimeoutException" in str(type(exc)):
                    print("All pages scraped successfully.")
                else:
                    print(f"Unexpected pagination exception: {exc}")
                break
                
        print(f"Scraping process complete. Total items saved: {rank - 1}")
        
    finally:
        driver.quit()