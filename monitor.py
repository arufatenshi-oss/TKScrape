import requests

URL = (
    "https://shop.celebratix.io/proxy/api/v2/consumers/Resale/tickets/2ae8sf"  # Replace with the exact URL from your cURL
)

headers = {
    # Replace this with the User-Agent you copied
    "User-Agent": "Mozilla/5.0 AppleWebKit/537.36 Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
    "Accept": "application/json, text/plain, */*",
}


def check_tickets():
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            # This prints the raw data so we can confirm it's working
            print(response.text[:1000])
        else:
            print("Request blocked or failed.")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    check_tickets()


https://shop.celebratix.io/proxy/api/v2/consumers/Resale/tickets/2ae8sf^
