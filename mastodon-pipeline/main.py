from src.extract import fetch_posts
from src.transform import transform_data

def run_pipeline():
    print("Fetching data...")
    raw_data = fetch_posts()

    if not raw_data:
        print("No data received")
        return

    print("Transforming data...")
    cleaned_data = transform_data(raw_data)

    print("\nSample Output:\n")
    for post in cleaned_data[:5]:
        print("-----")
        print(post)

if __name__ == "__main__":
    run_pipeline()