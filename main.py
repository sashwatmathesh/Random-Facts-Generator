import requests

# Technology category fact endpoint
url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

# Function to fetch and and display random technology-related fact
def get_random_technology_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_data = response.json()
        print(f"did you know? {fact_data['text']}")
    else:
        print("Failed to fetch a random fact")

# loop to call the function and q to quit
while True:
    user_input = input("Press Enter toget a random fact or type 'exit' to quit")
    if user_input.lower() == "exit":
        break
    get_random_technology_fact()