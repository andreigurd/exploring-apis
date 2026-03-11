import requests

# (My own GitHub profile)
url = "https://api.github.com/users/andreigurd"

response = requests.get(url)

print("Status Code:", response.status_code)


# Get specific data from the JSON
if response.status_code == 200:
    data = response.json()
    print("\nUsername:", data['login'])
    print("Name:", data['name'])
    print("Bio:", data['bio'])
    print("Public Repos:", data['public_repos'])
    print("Followers:", data['followers'])    
    print("Location:", data['location'])
    print("Account Created:", data['created_at'])
else:
    print('Username not found.')

# (data about the Python repository)


# (fake user data - great for testing)




