import os
import requests
from dotenv import load_dotenv

load_dotenv()

class News:
    def __init__(self):
        self.api_key = os.getenv("NEWS_API_KEY")
        self.base_url = "https://newsapi.org/v2/top-headlines"
        print(f"[DEBUG] API Key: {self.api_key}")

    def get_news(self, category="general", country="us"):
        try:
            params = {"category": category, "country": country, "apiKey": self.api_key, "pageSize": 5}
            res = requests.get(self.base_url, params=params).json()

            if res.get("status") != "ok":
                return f"Error fetching news: {res.get('message', 'Unknown error')}"

            headlines = [article["title"] for article in res["articles"]]
            return f"Top {category} news:\n" + "\n".join([f"- {h}" for h in headlines])

        except Exception as e:
            return f"Error fetching news: {e}"
if __name__ == "__main__":
    news = News()
    print(news.get_news(category="business"))