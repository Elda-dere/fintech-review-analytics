from google_play_scraper import reviews, Sort
import pandas as pd
import os

# App IDs — find these from Play Store URLs
APPS = {
    "CBE": "com.combanketh.mobilebanking",
    "BOA": "com.boa.boaMobileBanking",
    "Dashen": "com.dashen.dashensmart"
}

def scrape_bank(bank_name, app_id, count=500):
    print(f"Scraping {bank_name}...")
    result, _ = reviews(
        app_id,
        lang='en',
        country='et',
        sort=Sort.NEWEST,
        count=count
    )
    df = pd.DataFrame(result)
    df['bank'] = bank_name
    df['source'] = 'Google Play'
    return df

def main():
    all_reviews = []
    for bank, app_id in APPS.items():
        df = scrape_bank(bank, app_id)
        all_reviews.append(df)

    combined = pd.concat(all_reviews, ignore_index=True)
    # Keep only needed columns
    combined = combined[['content', 'score', 'at', 'bank', 'source']]
    combined.columns = ['review', 'rating', 'date', 'bank', 'source']

    os.makedirs('data/raw', exist_ok=True)
    combined.to_csv('data/raw/raw_reviews.csv', index=False)
    print(f"Saved {len(combined)} reviews")

if __name__ == "__main__":
    main()
    