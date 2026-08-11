import requests

# Create api_explorer.py
# Using the requests library and the JSONPlaceholder API (https://jsonplaceholder.typicode.com):
# GET all users and print each user's name and email
# GET all posts by user #3 (use query parameters)
# GET all comments on post #1 (endpoint: /posts/1/comments)
# POST a new post (simulated) and print the response


users = requests.get("https://jsonplaceholder.typicode.com/users")
print(users.status_code)

for user in users.json():
    print(f"Username: {user['username']}")
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
print()

post = requests.get("https://jsonplaceholder.typicode.com/posts?userId=3")
print(post.status_code)

for item in post.json():
    print(f"{item}")


print()
post_comments = requests.get(
    "https://jsonplaceholder.typicode.com/comments/", params={"postId": 1}
)
print(post_comments.status_code)
print(post_comments.json())
post_comments = post_comments.json()
print(f"postId: {post_comments['postId']}")
print(f"Comment name: {post_comments['name']}")
print(f"Comment body: {post_comments['email']}")
print()
