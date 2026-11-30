import csv

file_path = "data/input_products.csv"

with open(file_path, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    products = list(reader)

print("Total products:", len(products))

print("\nProduct list:")

for product in products:
    print(
        product["product_id"],
        "-",
        product["product_name"],
        "-",
        product["variant"]
    )

assert len(products) == 8, "Expected exactly 8 products"

assert len({p["product_id"] for p in products}) == 8, \
    "Duplicate product IDs found"

assert all(p["search_query"].strip() for p in products), \
    "Missing search query"

print("\nDataset validation successful!")