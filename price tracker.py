import requests
from bs4 import BeautifulSoup
from colorama import Fore, Style, init

init(autoreset=True)


def extract_price_from_html(html):
    soup = BeautifulSoup(html, "html.parser")

    selectors = [
        {"tag": "span", "class": "a-price-whole"},          # Amazon
        {"tag": "div", "class": "_30jeq3 _16Jk6d"},         # Flipkart
        {"tag": "span", "class": "amount"},                 # Croma
        {"tag": "span", "class": "pdp-price"},              # Myntra
    ]

    for s in selectors:
        price_tag = soup.find(s["tag"], class_=s["class"])
        if price_tag:
            price = ''.join(filter(str.isdigit, price_tag.text))
            if price:
                return int(price)

    return None


# ------------------------------
# MAIN FUNCTION TO FETCH PRODUCT PRICE
# ------------------------------

def get_price(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return extract_price_from_html(response.text)
        else:
            return None

    except Exception:
        return None


# ------------------------------
# COMPARE PRICES ACROSS WEBSITES
# ------------------------------

def compare_prices(links):
    prices = {}

    for site, url in links.items():
        print(f"\nChecking price on {site}...")
        price = get_price(url)
        prices[site] = price

        if price:
            print(f"Price found: ₹{price}")
        else:
            print("Price not available.")

    # Filter valid prices
    valid_prices = {site: price for site, price in prices.items() if price is not None}

    if not valid_prices:
        print("\nNo valid prices found. Try different product links.")
        return

    min_price = min(valid_prices.values())

    print("\n----------------------------")
    print("        PRICE REPORT        ")
    print("----------------------------\n")

    for site, price in valid_prices.items():
        if price == min_price:
            print(f"{site}: {Fore.GREEN}₹{price}  (BEST DEAL)")
        else:
            print(f"{site}: {Fore.RED}₹{price}  (NOT RECOMMENDED)")


# ------------------------------
# USER INPUT SECTION
# ------------------------------

amazon_link = input("Enter Amazon Product Link: ")
flipkart_link = input("Enter Flipkart Product Link: ")
croma_link = input("Enter Croma Product Link: ")
myntra_link = input("Enter Myntra Product Link: ")

links = {
    "Amazon": amazon_link,
    "Flipkart": flipkart_link,
    "Croma": croma_link,
    "Myntra": myntra_link
}

compare_prices(links)
