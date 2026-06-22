import requests

def fetch_page(url, headers):
    try:
        response = requests.get(url, headers=headers)
        response.encoding = "utf-8"
    except requests.exceptions.RequestException:
        print("Request error")
        return None

    if response.status_code != 200:
        print("Invalid status code")
        return None


    return response.text

