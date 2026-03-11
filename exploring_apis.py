import requests

#--------------------------- (My own GitHub profile)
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

#--------------------------- (data about the Python repository)

url = 'https://api.github.com/repos/python/cpython'

response = requests.get(url)

print("Status Code:", response.status_code)

# Get specific data from the JSON
if response.status_code == 200:
    data = response.json()
    print("\nDescription:", data['description'])
    print("watchers count:", data['watchers_count'])
    print("language:", data['language'])
    print("Forks Count:", data['forks_count'])
    print("open issues count:", data['open_issues_count'])    
    print("date created:", data['created_at'])
    print("stargazers count:", data['stargazers_count'])
else:
    print('File not found.')

#--------------------------- (fake user data - great for testing)


url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print("Status Code:", response.status_code)

# Get specific data from the JSON

if response.status_code == 200:
    data = response.json()
    for item in data:
        print("\nUsername:", item['username'])
        print("Name:", item['name'])
        print("Address:")
        print(" Street:", item['address']['street'])
        print(" Suite:", item['address']['suite'])
        print(" City:", item['address']['city'])
        print(" Zip code:", item['address']['zipcode'])
        print(" Geo:")
        print("   Latitude:", item['address']['geo']['lat'])
        print("   Longitude:", item['address']['geo']['lng'])
        print("Phone Number:", item['phone'])
        print("Website:", item['website'])    

else:
    print('Username not found.')


