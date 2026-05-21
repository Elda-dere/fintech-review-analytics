import psycopg2

# Change password to yours
conn = psycopg2.connect(
    dbname="bank_reviews",
    user="postgres",
    password="yourpassword",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS banks (
        bank_id SERIAL PRIMARY KEY,
        bank_name VARCHAR(100),
        app_name VARCHAR(150)
    );
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        review_id SERIAL PRIMARY KEY,
        bank_id INT REFERENCES banks(bank_id),
        review_text TEXT,
        rating INT,
        review_date DATE,
        sentiment_label VARCHAR(20),
        sentiment_score FLOAT,
        identified_theme VARCHAR(100),
        source VARCHAR(50)
    );
""")

# Insert the three banks
cur.execute("""
    INSERT INTO banks (bank_name, app_name) VALUES
    ('CBE', 'Commercial Bank of Ethiopia Mobile'),
    ('BOA', 'Bank of Abyssinia Mobile'),
    ('Dashen', 'Dashen Smart')
    ON CONFLICT DO NOTHING;
""")

conn.commit()
cur.close()
conn.close()
print("Database and tables created successfully.")
