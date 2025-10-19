import requests
from bs4 import BeautifulSoup

# Step 1: Define the base URL
base_url = "https://quotes.toscrape.com"

# Step 2: Start crawling the first page
url = f"{base_url}/page/1/"

while url:
    print(f"Crawling: {url}")

    # Step 3: Get the page content
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 4: Extract the quotes and authors
    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()
        print(f"{author}: {text}")

    # Step 5: Find the 'Next' page link
    next_button = soup.find("li", class_="next")
    if next_button:
        next_page = next_button.find("a")["href"]
        url = base_url + next_page
    else:
        url = None

print("✅ Crawling complete!")
