"""
Exercise: API Explorer
Module 4 — REST API Fundamentals
Lesson 1 — Practice Exercise
Estimated time: 30 minutes

Objective: Make your first real API calls using the requests library.

Before you start:
    Make sure your virtual environment is active:
        source venv/bin/activate   # Mac/Linux
        venv\\Scripts\\activate     # Windows
    And requests is installed:
        pip install -r requirements.txt

API: JSONPlaceholder — https://jsonplaceholder.typicode.com
No authentication required. It's a free, fake REST API for testing.
"""

import requests

# Make sure you've activated your virtual environment and installed requirements.txt

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# TASK 1: GET all users
# GET requests retrieve data from the server — no body needed.
# ============================================================

print("TASK 1: All Users")
print("-" * 40)
# Your code here
# TODO: Make a GET request to BASE_URL + "/users"
response = requests.get(BASE_URL + "/users")
# TODO: Print the status code
print(response.status_code)
# TODO: Print the total number of users (len of the JSON response)
# can do a simple print of the data to find the corresponding keys for access
print(len(response.json()))
# TODO: For each user, print their name and email
for user in response.json():
    print()
    print(f"Email: {user["name"]}")
    print(f"Name: {user["email"]}")

# ============================================================
# TASK 2: GET posts by user #3
# Query parameters (?key=value) filter the results server-side.
# ============================================================
print("\nTASK 2: Posts by User #3")
print("-" * 40)
# Your code here
# TODO: Make a GET request to /posts with params={"userId": 3}
response = requests.get(BASE_URL + "/posts", params={"userId": 3})
# TODO: Print the status code and number of posts found
print((response.status_code), len(response.json()))
# TODO: Print the title of the first 3 posts
# counter for limits. There's probably a better way
counter = 0
for post in response.json():
    counter += 1
    if counter == 4:
        break
    else:
        print(f"{post['title']}")


# ============================================================
# TASK 3: GET comments on post #1 (nested resource)
# /posts/1/comments means "comments belonging to post 1"
# ============================================================

print("\nTASK 3: Comments on Post #1")
print("-" * 40)
# Your code here
# TODO: Make a GET request to /posts/1/comments
response = requests.get(BASE_URL + "/posts/1/comments")
# TODO: Print the status code and number of comments
print(response.status_code)
# TODO: Print the email and first 60 chars of body for the first 2 comments
# test
# print(response.json())
counter = 0
for comment in response.json():
    counter += 1
    # feel like this could be more efficient
    if counter == 3:
        break
    else:
        print()
        print(f"Email: {comment['email']}")
        print(f"Text: {comment['body'][:60]}...")

# ============================================================
# TASK 4: POST a new post
# POST creates a new resource. Send data in the json= parameter.
# JSONPlaceholder simulates this — returns a realistic response but doesn't persist.
# ============================================================

print("\nTASK 4: Create a New Post (POST)")
print("-" * 40)
# Your code here
# TODO: Make a POST request to /posts with json={...}
# Include: title, body, userId (use 1)
new_post = {
    "title": "My First API Post",
    "body": "This was created by sending a POST request!",
    "userId": 1,
}
response = requests.post(BASE_URL + "/posts", json=new_post)
# TODO: Print the status code (should be 201 Created)
# 201 is a redirect
print(response.status_code)
# TODO: Print the id and title of the created post
print()
print(f"{response.json()["id"]}\n{response.json()['title']}")

# Expected output example:
# TASK 1: All Users
# ----------------------------------------
# Status: 200
# Users found: 10
# Leanne Graham           Sincere@april.biz
# ...
