import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# should be a successful http 200 code if the api was accessed correctly
print(f"Status code - {response.status_code}")
# print the headers by the key provided.
# I need to refresh myself as to what the headers are
print(f"Headers of the return {response.headers['Content-Type']}")

# space
print()

post = response.json()
# we have a json obj of data and it's like a dict where we access the value
# like a key(specific to the api call response returned)
print(f"Post title: {post['title']}")
print(f"Post body: {post['body'][:80]}")
print(f"Post author: {post['userId']}")

# params is new to us. That is like a similar thing to the ?userId=1
# in a way but isn't exactly the same.
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts", params={"userId": 1}
)

posts = response.json()

for post in posts[:3]:
    print(f"  [{post['id']}] {post['title'][:50]}...")

new_post = {
    "title": "My First API Post",
    "body": "This was created by sending a POST request!",
    "userId": 1,
}

# Take note that the api doesn't actually save the data


# we use a post request to create a obj. We specify the json here and that
# is new to use.
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)

# 201 is for a redirect right?
print(f"\nCreate Status: {response.status_code}")  # 201 = Created
# grab the obj that was created
created = response.json()
# display
print(f"Created post with id: {created['id']}")
# display
print(f"Title: {created['title']}")
