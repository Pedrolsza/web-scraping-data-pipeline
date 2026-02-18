import requests
from bs4 import BeautifulSoup


def scrape_quotes(base_url: str):
    data = []
    page = 1

    while True:
        url = f"{base_url}/page/{page}/"
        print(f"Coletando: {url}")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.RequestException:
            break

        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("span", class_="text")
        authors = soup.find_all("small", class_="author")

        if not quotes:
            break

        for quote, author in zip(quotes, authors):
            data.append({
                "quote": quote.text.strip(),
                "author": author.text.strip(),
                "page": page
            })

        page += 1

    return data
