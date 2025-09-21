from serpapi import GoogleSearch

params = {
  "q": "Coffee",
  "location": "Austin, Texas, United States",
  "hl": "en",
  "gl": "us",
  "google_domain": "google.com",
  "api_key": "7ce18748011447a725cc6e8bf5112011bc714948cd10075654c7933b773b9520"
}

search = GoogleSearch(params)
results = search.get_dict()