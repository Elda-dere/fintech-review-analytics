import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Define your themes and their keywords
THEMES = {
    "Login & Access":         ["login", "otp", "password", "sign in",
                                "access", "fingerprint", "authentication"],
    "Transaction Performance":["transfer", "slow", "failed", "pending",
                                "transaction", "payment", "delay"],
    "UI & Design":            ["interface", "design", "easy", "confusing",
                                "navigation", "update", "look"],
    "Customer Support":       ["support", "response", "service", "help",
                                "contact", "agent", "complaint"],
    "Feature Requests":       ["feature", "add", "need", "want",
                                "budgeting", "dark mode", "notification"]
}

def assign_theme(review_text):
    review_lower = str(review_text).lower()
    for theme, keywords in THEMES.items():
        if any(kw in review_lower for kw in keywords):
            return theme
    return "General"

def run_thematic(input_path, output_path):
    df = pd.read_csv(input_path)
    df['identified_theme'] = df['review'].apply(assign_theme)

    # Add review_id
    df.insert(0, 'review_id', range(1, len(df) + 1))

    # Rename for final schema
    df = df.rename(columns={'review': 'review_text'})

    df.to_csv(output_path, index=False)
    print(f"Theme counts:\n{df['identified_theme'].value_counts()}")
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    run_thematic(
        'data/raw/sentiment_reviews.csv',
        'data/raw/final_reviews.csv'
    )
    