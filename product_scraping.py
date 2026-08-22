import requests
import json
from bs4 import BeautifulSoup
import pandas as pd

API_KEY = "356b71ebdfc8c2f47b4832a8"
Exchange_url = "https://v6.exchangerate-api.com/v6/356b71ebdfc8c2f47b4832a8/pair/KES/GBP"

data = requests.get(Exchange_url).json()
rate = data["conversion_rate"]





url = "https://www.jumia.co.ke/"
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2_1) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15"}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.content, "html.parser")
selected_product_card = soup.select('article.prd')
try:
    cleaned_product_list = []
    for product in selected_product_card:
        name = product.select_one(".name").text
        price = product.select_one(".prc").text
        corrected_price = price.replace("KSh", "").replace(",", "").strip()

        if "-" in corrected_price:
            corrected_price = corrected_price.split("-")[0].strip()


        Initial_price = float(corrected_price)
        converted_currency = round(Initial_price * rate, 2)
   

        
   

        stored_products = {
            "name": name,
            "price(Ksh)": Initial_price,
            "converted_currency (£)": converted_currency
        }
        cleaned_product_list.append(stored_products)
       
except ValueError:
    print(f"Something wrong happended: {ValueError}")
with open("cleaned_product_list.json", "w") as f:
    json.dump(cleaned_product_list, f, indent=4)

df = pd.DataFrame(cleaned_product_list)
df.to_excel("jumia-products.xlsx")
print(df)
