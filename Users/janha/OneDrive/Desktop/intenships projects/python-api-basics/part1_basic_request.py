import requests

# Define the URL (Bitcoin price API)
url = url = "https://jsonplaceholder.typicode.com/posts/1"
# Send GET request
response = requests.get(url)

# Print the response object
print(response)