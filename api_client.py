import requests

# Datainhämtning och hantering av API-relaterade fel

def collect_security_information(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        security_information = response.json()

    except requests.exceptions.Timeout as error:
        print(f"Connection timed out: {error}")
        return None
    
    except requests.exceptions.ConnectionError as error:
        print(f"Connection Error: {error}")
        return None

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")
        return None

    except requests.exceptions.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")
        return None
         
    return security_information