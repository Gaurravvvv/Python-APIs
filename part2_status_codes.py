"""
Part 2: Status Codes and JSON Parsing
=====================================
Difficulty: Beginner+

Learn:
- Understanding HTTP status codes
- Parsing JSON data like a Python dictionary
- Accessing specific fields from API response
"""

import requests

print("=== Understanding Status Codes ===\n")

# Example 1: Successful request (200 OK)
print("--- Example 1: Valid Request ---")
url_valid = "https://jsonplaceholder.typicode.com/posts/1/comments"
response = requests.get(url_valid)

data = response.json()

if response.status_code == 200:
    print(data)
else:
    print("Resource not found!")

# print(f"URL: {url_valid}")
# print(f"Status Code: {response.status_code}")
# print(f"Success? {response.status_code == 200}")

# print("Phone : " , data['phone'])


# # Example 2: Not Found (404)
# print("\n--- Example 2: Invalid Request (404) ---")
# url_invalid = "https://jsonplaceholder.typicode.com/posts/99999"
# response_404 = requests.get(url_invalid)

# print(f"URL: {url_invalid}")
# print(f"Status Code: {response_404.status_code}")
# print(f"Found? {response_404.status_code == 200}")


# # Example 3: Parsing JSON Data
# print("\n--- Example 3: Parsing JSON ---")
# url = "https://jsonplaceholder.typicode.com/users/1"
# response = requests.get(url)

# # Convert response to Python dictionary
# data = response.json()

# # Access specific fields
# print(f"Full Name: {data['name']}")
# print(f"Username: {data['username']}")
# print(f"Email: {data['email']}")
# print(f"City: {data['address']['city']}")
# print(f"Company: {data['company']['name']}")


# # Example 4: Working with a list of items
# print("\n--- Example 4: List of Items ---")
# url_list = "https://jsonplaceholder.typicode.com/posts?userId=1"
# response = requests.get(url_list)
# posts = response.json()

# print(f"User 1 has {len(posts)} posts:")
# for i, post in enumerate(posts[:3], 1):  # Show first 3
#     print(f"  {i}. {post['title'][:40]}...")


# # --- COMMON STATUS CODES ---
# print("\n--- Common HTTP Status Codes ---")
# status_codes = {
#     200: "OK - Request successful",
#     201: "Created - Resource created",
#     400: "Bad Request - Invalid syntax",
#     401: "Unauthorized - Authentication required",
#     403: "Forbidden - Access denied",
#     404: "Not Found - Resource doesn't exist",
#     500: "Internal Server Error - Server problem"
# }

# for code, meaning in status_codes.items():
#     print(f"  {code}: {meaning}")


# --- EXERCISES ---
#
# Exercise 1: Fetch user with ID 5 and print their phone number
#             URL: https://jsonplaceholder.typicode.com/users/5


"""
=== Understanding Status Codes ===

--- Example 1: Valid Request ---
URL: https://jsonplaceholder.typicode.com/users/5
Status Code: 200
Success? True
Phone :  (254)954-1289

"""
#
# Exercise 2: Check if a resource exists before printing data
#             if response.status_code == 200:
#                 print(data)
#             else:
#                 print("Resource not found!")

"""
=== Understanding Status Codes ===

--- Example 1: Valid Request ---
Resource not found!

"""
#
# Exercise 3: Count how many comments are on post ID 1
#             URL: https://jsonplaceholder.typicode.com/posts/1/comments


"""
[
  {
    "postId": 1,
    "id": 1,
    "name": "id labore ex et quam laborum",
    "email": "Eliseo@gardner.biz",
    "body": "laudantium enim quasi est quidem magnam voluptate ipsam eos\ntempora quo necessitatibus\ndolor quam autem quasi\nreiciendis et nam sapiente accusantium"
  },
  {
    "postId": 1,
    "id": 2,
    "name": "quo vero reiciendis velit similique earum",
    "email": "Jayne_Kuhic@sydney.com",
    "body": "est natus enim nihil est dolore omnis voluptatem numquam\net omnis occaecati quod ullam at\nvoluptatem error expedita pariatur\nnihil sint nostrum voluptatem reiciendis et"
  },
  {
    "postId": 1,
    "id": 3,
    "name": "odio adipisci rerum aut animi",
    "email": "Nikita@garfield.biz",
    "body": "quia molestiae reprehenderit quasi aspernatur\naut expedita occaecati aliquam eveniet laudantium\nomnis quibusdam delectus saepe quia accusamus maiores nam est\ncum et ducimus et vero voluptates excepturi deleniti ratione"
  },
  {
    "postId": 1,
    "id": 4,
    "name": "alias odio sit",
    "email": "Lew@alysha.tv",
    "body": "non et atque\noccaecati deserunt quas accusantium unde odit nobis qui voluptatem\nquia voluptas consequuntur itaque dolor\net qui rerum deleniti ut occaecati"
  },
  {
    "postId": 1,
    "id": 5,
    "name": "vero eaque aliquid doloribus et culpa",
    "email": "Hayden@althea.biz",
    "body": "harum non quasi et ratione\ntempore iure ex voluptates in ratione\nharum architecto fugit inventore cupiditate\nvoluptates magni quo et"
  }
]
"""
