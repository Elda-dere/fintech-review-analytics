import pandas as pd

def load_and_clean(input_path, output_path):
    df = pd.read_csv(input_path)

    print(f"Before cleaning: {len(df)} rows")

    # Remove duplicates
    df.drop_duplicates(subset='review', inplace=True)

    # Drop rows missing review or rating
    missing_before = df.isnull().sum()
    print(f"Missing values:\n{missing_before}")
    df.dropna(subset=['review', 'rating'], inplace=True)

    # Normalize dates
    df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')

    # Make sure rating is integer
    df['rating'] = df['rating'].astype(int)

    print(f"After cleaning: {len(df)} rows")
    df.to_csv(output_path, index=False)
    print(f"Saved to {output_path}")
    return df

if __name__ == "__main__":
    load_and_clean(
        'data/raw/raw_reviews.csv',
        'data/raw/clean_reviews.csv'
    )
    