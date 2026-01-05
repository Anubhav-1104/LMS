# import requests

# API_KEY = "3bf5db7e768b4397a02f0b682363be745555"

# def search_books(query):
#     url = "https://api.bigbookapi.com/search-books"
#     params = {
#         "api-key": API_KEY,
#         "query": query
#     }
#     response = requests.get(url, params=params)
#     return response.json()

# def get_book_id(query):
#     result = search_books(query)
    
#     # Find exact match (case-insensitive)
#     for book in result['books']:
#         if book[0]['title'].lower() == query.lower():
#             return book[0]['id']
    
#     # If no exact match found, return None or the first result
#     print(f"Warning: No exact match found for '{query}'")
#     return None

# # Usage
# search_query = "Harry Potter and the sorcerer's stone"
# book_id = get_book_id(search_query)

# if book_id:
#     print(f"{book_id}")
# else:
#     print("Book not found")
