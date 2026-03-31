print("\n\n--- Starting Task 1 ---\n")
# Part A : Write 

try:
    # 1 writing the given five lines
    f = open("python_notes.txt", "w", encoding="utf-8")

    f.write("Topic 1: Variables store data. Python is dynamically typed.\n")
    f.write("Topic 2: Lists are ordered and mutable.\n")
    f.write("Topic 3: Dictionaries store key-value pairs.\n")
    f.write("Topic 4: Loops automate repetitive tasks.\n")
    f.write("Topic 5: Exception handling prevents crashes.\n")

    f.close()
    print("File written successfully.")

except:
    print("Could not write to file.")


# 2 append two more lines

try:
    f = open("python_notes.txt", "a", encoding="utf-8")

    f.write("Topic 6: Functions help organize code.\n")
    f.write("Topic 7: File handling helps store information.\n")

    f.close()
# 3 printing the confirmation message    
    print("Lines appended.")

except:
    print("Could not append to file.")


# -------- Part B : Read --------

try:
#1 reading the file back and printing each line in said format    
    f = open("python_notes.txt", "r", encoding="utf-8")

    lines = f.readlines()
    f.close()

    print("\nPython Notes:\n")

#2 counting and printing the total numbers of line
    count = 1
    for line in lines:
        print(str(count) + ". " + line.strip())
        count += 1

    print("\nTotal number of lines:", len(lines))

except:
    print("Could not read the file.")


#3 Keyword Search

word = input("\nEnter a keyword to search: ").lower()

found = False

for line in lines:
    if word in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching topic found.")

print("\n--- Task 1 Completed ---")

print("\n\n--- Starting Task 2 ---\n")

import requests

# -------- Step 1 : Fetch and display products  --------
print("\nFetching products...")

url = "https://dummyjson.com/products?limit=20"

try:
    response = requests.get(url)
    data = response.json()
    products = data["products"]

    print("\nID | Title | Category | Price | Rating")
    print("--------------------------------------")

    for p in products:
        print(p["id"], "|", p["title"], "|", p["category"], "| $", p["price"], "|", p["rating"])

except:
    print("Error fetching products")


# -------- Step 2 : Filter and sort --------

print("\nProducts with rating >= 4.5")

filtered = []

for p in products:
    if p["rating"] >= 4.5:
        filtered.append(p)

filtered.sort(key=lambda x: x["price"], reverse=True)

for p in filtered:
    print(p["title"], "- $", p["price"], "- Rating:", p["rating"])


# -------- Step 3 : Laptops category --------

print("\nLaptop products")

try:
    url2 = "https://dummyjson.com/products/category/laptops"
    response2 = requests.get(url2)

    data2 = response2.json()
    laptops = data2["products"]

    for l in laptops:
        print(l["title"], "- $", l["price"])

except:
    print("Error fetching laptops")


# -------- Step 4 : POST request --------

print("\nSending new product")

new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

try:
    url3 = "https://dummyjson.com/products/add"
    response3 = requests.post(url3, json=new_product)

    print("Response:")
    print(response3.json())

except:
    print("POST request failed")
print("\n--- Task 2 Completed ---") 

print("\n\n--- Starting Task 3 ---\n")
import requests


# -------- Part A : Guarded Calculator --------

def safe_divide(a, b):
    try:
        result = a / b
        return result

    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

    except TypeError:
        return "Error: Invalid input types"


print("\n--- Guarded Calculator ---")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


# -------- Part B : Guarded File Reader --------

def read_file_safe(filename):
    try:
        f = open(filename, "r", encoding="utf-8")
        content = f.read()
        f.close()
        return content

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

    finally:
        print("File operation attempt complete.")


print("\n--- File Reader ---")

print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))


# -------- Part C : Robust API Calls --------

print("\n--- Robust API Call ---")

url = "https://dummyjson.com/products?limit=5"

try:
    response = requests.get(url, timeout=5)
    data = response.json()

    for p in data["products"]:
        print(p["title"], "-", p["price"])

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")

except Exception as e:
    print("Error:", e)
print("\n--- Task 1 Completed ---")

# -------- Part D : Input Validation Loop --------

print("\n--- Product Lookup ---")

while True:
    
    user_input = input("Enter product ID (1-100) or quit: ")

    if user_input.lower() == "quit":
        print("Exiting program")
        break

    # check integer
    if not user_input.isdigit():
        print("Please enter a valid number")
        continue

    product_id = int(user_input)

    if product_id < 1 or product_id > 100:
        print("ID must be between 1 and 100")
        continue

    url = f"https://dummyjson.com/products/{product_id}"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 404:
            print("Product not found.")

        elif response.status_code == 200:
            product = response.json()
            print("Title:", product["title"])
            print("Price:", product["price"])

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")

    except Exception as e:
        print("Error:", e)
print("\n--- Task 3 Completed ---")     


print("\n\n--- Starting Task 4 ---\n")
import requests
from datetime import datetime


# function to write logs
def log_error(function_name, error_type, message):
    
    time_now = datetime.now()

    log_line = f"[{time_now}] ERROR in {function_name}: {error_type} — {message}\n"

    file = open("error_log.txt", "a", encoding="utf-8")
    file.write(log_line)
    file.close()


print("\n--- Logging Errors ---")


# -------- 1. Trigger Connection Error --------

try:
    bad_url = "https://this-host-does-not-exist-xyz.com/api"
    requests.get(bad_url, timeout=5)

except requests.exceptions.ConnectionError:
    print("Connection error occurred and logged")
    log_error("fetch_products", "ConnectionError", "No connection could be made")


# -------- 2. Trigger HTTP Error --------

url = "https://dummyjson.com/products/999"

try:
    response = requests.get(url, timeout=5)

    if response.status_code != 200:
        print("Product not found and logged")
        log_error("lookup_product", "HTTPError", "404 Not Found for product ID 999")

except Exception as e:
    log_error("lookup_product", "UnexpectedError", str(e))


# -------- 3. Read and Print Log File --------

print("\n--- Error Log File ---")

try:
    file = open("error_log.txt", "r", encoding="utf-8")
    
    for line in file:
        print(line.strip())
    
    file.close()

except FileNotFoundError:
    print("No log file found yet.")

print("\n--- Task 4 Completed ---")      