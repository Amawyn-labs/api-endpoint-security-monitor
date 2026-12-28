import json

def load_config():
    try:
        with open("config.json", "r", encoding="utf-8") as file:
            config_data = json.load(file)
    
    except FileNotFoundError as error:
        print(f"Missing file: {error}")
        return None

    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}")
        return None
    
    return config_data



def validate_config(config_data):
    if not isinstance(config_data, dict):
        print("Invalid configuration: Expected a dictionary.")
        return False

    required_fields = ["api_url", "critical_patch_threshold"]
    
    for field in required_fields:
        if field not in config_data:
            print(f"Missing required field: {field}")
            return False

    # Kontrollera att värdet för api_url är en sträng
    if not isinstance(config_data["api_url"], str):
        print(f"Invalid datatype: api_url must be a string.")
        return False

    # Kontrollera att värdet för critical_patch_threshold är en integer
    if not isinstance(config_data["critical_patch_threshold"], int):
        print(f"Invalid datatype: critical_patch_threshold must be an integer.")
        return False

    if config_data["api_url"] == "":
        print("URL is an empty string.")
        return False

    if config_data["critical_patch_threshold"] <= 0:
        print("critical_patch_threshold must be greater than 0.")
        return False

    
    return True

