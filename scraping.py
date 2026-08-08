import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = []

for book in soup.select("article.product_pod"):

    title = book.h3.a["title"]

    price = book.select_one(".price_color").text.strip()

    rating = book.select_one("p.star-rating")["class"][1]

    availability = book.select_one(".availability").get_text(strip=True)

    

    products.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Availability": availability
    })

df = pd.DataFrame(products)
df.to_csv("raw_books.csv", index=False)
# import pandas as pd

df = pd.read_csv("raw_books.csv")
# 2. Rename columns professionally
df = df.rename(columns={
    "Title": "Product",
    "Price": "Price",
    "Rating": "Rating",
    "Availability": "Availability"
})

# 3. Remove duplicate products
df = df.drop_duplicates(subset=["Product"])


# 4. Clean Price
# Removes £ / Â£ and converts price to number
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# 5. Convert Rating words into numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_map)

# 6. Clean Availability
df["Availability"] = df["Availability"].str.strip()

# 7. Handle missing values
df["Price"] = df["Price"].fillna(df["Price"].median())
df["Rating"] = df["Rating"].fillna(df["Rating"].median())
df["Availability"] = df["Availability"].fillna("Unknown")

# 8. Filter products with rating 3 or higher
df = df[df["Rating"] >= 3]

# 9. Sort by Price — highest to lowest
df = df.sort_values(by="Price", ascending=False)

# 10. Reset index after filtering/sorting
df = df.reset_index(drop=True)

# 11. Show final cleaned data
print(df.to_string(index=False, justify="left"))

# 12. Export final data as CSV
df.to_csv("cleaned_books.csv", index=False)

# 13. Export final data as Excel
df.to_excel("cleaned_books.xlsx", index=False)

print("\nCleaning complete!")
print("CSV and Excel files saved successfully.")

print(df)
