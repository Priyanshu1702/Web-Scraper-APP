import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

def scrape_quotes(url, fields, use_selenium=True):
    quotes_data = []

    try:
        # Always use Selenium now
        options = Options()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)
        driver.get(url)
        time.sleep(3)

        quote_blocks = driver.find_elements("css selector", "div.quote")
        for block in quote_blocks:
            record = {}
            if 'quote' in fields:
                record['Quote'] = block.find_element("css selector", "span.text").text
            if 'author' in fields:
                record['Author'] = block.find_element("css selector", "small.author").text
            if 'tags' in fields:
                tags = block.find_elements("css selector", "div.tags a.tag")
                record['Tags'] = ', '.join([t.text for t in tags])
            quotes_data.append(record)

        driver.quit()

        df = pd.DataFrame(quotes_data)
        df.to_csv("output.csv", index=False)
        return df

    except Exception as e:
        print("Error scraping:", e)
        return pd.DataFrame()
