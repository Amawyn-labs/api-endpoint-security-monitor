import api_client
import config_loader
import security_checks
    
# python -m http.server 8000 --bind 127.0.0.1 --directory api_data
# ctrl + c

def main():
    # Läs in regler från config  
    config_rules = config_loader.load_config()

    # Kontrollera om configfilen kunde läsas in
    if config_rules is None:
        print("Configuration loading failed.")
        return

    # Kontrollera om configreglerna är giltiga
    if not config_loader.validate_config(config_rules):
        print("Invalid configuration.")
        return
    
    # Tilldela url-värdet från configdatan till en variabel
    url = config_rules["api_url"]

    # Läs in säkerhetsdatan och spara i en variabel
    security_information = api_client.collect_security_information(url)

    # Kontrollera om datainsamlingen misslyckades.
    if security_information is None:
        print("Collection of security information failed.")
        return

    validated_security_information = api_client.validate_security_information(security_information)

    if validated_security_information is None:
        print("Security data validation failed.")
        return

    valid_endpoints, invalid_endpoints = validated_security_information

    
    print("Analysis commenced.")

    threshold = config_rules["critical_patch_threshold"]

    results = []


    for endpoint in valid_endpoints:
        
        antivirus_status, antivirus_reason = security_checks.check_antivirus_status(endpoint)
        antivirus_check_result = {}
        antivirus_check_result["hostname"] = endpoint.get("hostname")
        antivirus_check_result["check"] = "Antivirus_status"
        antivirus_check_result["status"] = antivirus_status
        antivirus_check_result["reason"] = antivirus_reason

        results.append(antivirus_check_result)
        
        patch_status, patch_reason = security_checks.check_patch_status(endpoint, threshold)
        patch_check_result = {}
        patch_check_result["hostname"] = endpoint.get("hostname")
        patch_check_result["check"] = "Patch_status"
        patch_check_result["status"] = patch_status
        patch_check_result["reason"] = patch_reason

        results.append(patch_check_result)


main()






    


# Övergripande datastruktur och enhetens identitet
#def security_information_validation():



# Kollar fältet antivirus_enabled
#def antivirus_status_check():



# Kollar fältet critical_patch_pending_days
#def patch_pending_check():