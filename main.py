import pandas as pd
from scraper import scrape_quotes
import os


def run_pipeline():
    url = "https://quotes.toscrape.com"

    data = scrape_quotes(url)

    if not data:
        print("Nenhum dado coletado.")
        return

    df = pd.DataFrame(data)

    os.makedirs("data", exist_ok=True)
    output_path = "data/quotes.csv"

    df.to_csv(output_path, index=False)

    print(f"Pipeline executado com sucesso! Arquivo salvo em {output_path}")


if __name__ == "__main__":
    run_pipeline()
