import re

def clean_html(raw_html):
    clean_text = re.sub('<.*?>', '', raw_html)
    return clean_text

def transform_data(posts):
    cleaned = []

    for post in posts:
        cleaned_post = {
            "username": post["account"]["username"],
            "content": clean_html(post["content"]),
            "likes": post["favourites_count"],
            "timestamp": post["created_at"]
        }
        cleaned.append(cleaned_post)

    return cleaned