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

# Kontrollera att inhämtad data är en lista
def validate_security_information(security_information):
    if not isinstance(security_information, list):
        print("Invalid data: Expected a list.")
        return None

    # Skapa två listor för att separera giltiga och ogiltiga data
    valid_endpoints = []

    invalid_endpoints = []

    # Kontrollera att varje post är en dictionary
    for endpoint in security_information:
        if not isinstance(endpoint, dict):
            invalid_endpoints.append(endpoint)
            continue

        # Kontrollera att värdet för nyckeln hostname är en sträng och inte tom.
        hostname = endpoint.get("hostname")
        if not isinstance(hostname, str) or hostname == "":
            invalid_endpoints.append(endpoint)
            continue
       
        valid_endpoints.append(endpoint)

    return valid_endpoints, invalid_endpoints


