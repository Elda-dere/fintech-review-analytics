from transformers import pipeline
import pandas as pd

def run_sentiment(input_path, output_path):
    df = pd.read_csv(input_path)

    print("Loading model...")
    sentiment_pipe = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )

    labels = []
    scores = []

    for i, review in enumerate(df['review']):
        try:
            # Truncate to 512 chars to avoid token limit errors
            result = sentiment_pipe(str(review)[:512])[0]
            labels.append(result['label'])
            scores.append(round(result['score'], 4))
        except Exception as e:
            labels.append('NEUTRAL')
            scores.append(0.0)

        if i % 100 == 0:
            print(f"Processed {i}/{len(df)}")

    df['sentiment_label'] = labels
    df['sentiment_score'] = scores
    df.to_csv(output_path, index=False)
    print(f"Done. Saved to {output_path}")

if __name__ == "__main__":
    run_sentiment(
        'data/raw/clean_reviews.csv',
        'data/raw/sentiment_reviews.csv'
    )
    