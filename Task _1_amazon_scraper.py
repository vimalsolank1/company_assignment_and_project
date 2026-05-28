import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time

#  store all scraped product details in empty list
all_products = []

#headers to avoid request blocking from Amazon
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}
#scrape data from first 5 pages of amazone laptop product
for page in range(1, 6):

    print(f"Scraping Page {page}...")
    # amazon search page url
    url = f"https://www.amazon.in/s?k=laptop&page={page}"

    # send request to amazon with timeout 10 seconds
    response = requests.get(url, headers=headers, timeout=10)

    #parse html content
    soup = BeautifulSoup(response.content, "html.parser")

    #get all product container in html page
    products = soup.find_all("div", {"data-component-type": "s-search-result"})

    # loop through each product
    for product in products:

        #extract product title
        try:
            title = product.h2.text.strip()
        except:
            title = "Not Available"

        # extract product price
        try:
            price = product.find("span", class_="a-price-whole").text.strip()
        except:
            price = "Not Available"
        # extract product rating
        try:
            rating = product.find("span", class_="a-icon-alt").text.strip()
        except:
            rating = "Not Available"

        #extract image url
        try:
            image = product.find("img")["src"]
        except:
            image = "Not Available"

        # check product is ad or organic result
        try:
            sponsored = product.find("span", string="Sponsored")

            if sponsored:
                result_type = "Ad"
            else:
                result_type = "Organic"
        except:
            result_type = "Organic"


        #store extracted data
        product_data = {
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Image": image,
            "Result Type": result_type
        }

        # add product data into list
        all_products.append(product_data)
    # delay between requests
    time.sleep(2)

# convert list into dataframe
df = pd.DataFrame(all_products)

#create timestamp for unique filename
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# output csv filename
file_name = f"amazon_laptop_data_{timestamp}.csv"

# save dataframe into csv
df.to_csv(file_name, index=False)

print("data saved successfully")
print("File Name:-", file_name)
print("Total Products:-", len(df))