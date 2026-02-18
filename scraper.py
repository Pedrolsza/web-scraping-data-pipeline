import requests
from bs4 import BeautifulSoup


def scrape_quotes(url: str):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Erro na requisição: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    data = []

    for quote, author in zip(quotes, authors):
        data.append({
            "quote": quote.text.strip(),
            "author": author.text.strip()
        })

    return data
