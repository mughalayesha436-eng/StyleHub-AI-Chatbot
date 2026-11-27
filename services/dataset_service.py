
import pandas as pd

# Load the StyleHub dataset
data = pd.read_csv("datasets/stylehub_data.csv")

# Display the complete dataset
print(data)

# Display only products
products = data[data["record_type"] == "Product"]

print("\nStyleHub Products:")
print(products[["name", "category", "price", "stock"]])

# Search for a product by name
def search_product(product_name):

    results = products[
        products["name"].str.contains(
            product_name, case=False, na=False
        )
    ]

    if not results.empty:
        return results[["name", "category", "price", "size", "color", "stock"]]

    return "Sorry, this product was not found."


# Test the search function
print("\nSearching for Cotton Kurti:")
print(search_product("Cotton Kurti"))
