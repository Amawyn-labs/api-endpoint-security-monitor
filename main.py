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

    # Spara gränsvärdet
    threshold = config_rules["critical_patch_threshold"]

    check_results = []

    for endpoint in valid_endpoints:
        
        antivirus_status, antivirus_reason = security_checks.check_antivirus_status(endpoint)
        antivirus_check_result = {}
        antivirus_check_result["hostname"] = endpoint.get("hostname")
        antivirus_check_result["check"] = "Antivirus_status"
        antivirus_check_result["status"] = antivirus_status
        antivirus_check_result["reason"] = antivirus_reason

        check_results.append(antivirus_check_result)
        
        patch_status, patch_reason = security_checks.check_patch_status(endpoint, threshold)
        patch_check_result = {}
        patch_check_result["hostname"] = endpoint.get("hostname")
        patch_check_result["check"] = "Patch_status"
        patch_check_result["status"] = patch_status
        patch_check_result["reason"] = patch_reason

        check_results.append(patch_check_result)

    findings_report(valid_endpoints, invalid_endpoints, check_results)



# Rapporteringsfunktion

def findings_report(valid_endpoints, invalid_endpoints, check_results):
    print("=================================")
    print("--ENDPOINT SECURITY MONITOR 1.0--")
    print("=================================")
    print()
    print("SCAN SUMMARY")
    print(f"Endpoints received: {len(valid_endpoints) + len(invalid_endpoints)}")
    print(f"Endpoints analyzed: {len(valid_endpoints)}")
    print(f"Endpoints excluded: {len(invalid_endpoints)}")
    print()
    print("SECURITY CHECK SUMMARY")

    antivirus_pass = 0
    antivirus_fail = 0
    antivirus_unknown = 0
    patch_pass = 0
    patch_fail = 0 
    patch_unknown = 0
    
    for result in check_results:
        if result["check"] == "Antivirus_status":
            if result["status"] == "Pass":
                antivirus_pass += 1
    
            elif result["status"] == "Fail":
                antivirus_fail += 1
    
            else:
                antivirus_unknown += 1
    
        elif result["check"] == "Patch_status":
            if result["status"] == "Pass":
                patch_pass += 1
    
            elif result["status"] == "Fail":
                patch_fail += 1
    
            else:
                patch_unknown += 1

    print(f"Antivirus enabled: {antivirus_pass} Pass, {antivirus_fail} Fail, {antivirus_unknown} Unknown")
    print(f"Critical patches: {patch_pass} Pass, {patch_fail} Fail, {patch_unknown} Unknown")
    print()
    print("SECURITY FINDINGS")

    for result in check_results:
        if result["status"] == "Fail":
            print(f"{result["hostname"]} - {result["reason"]}")

    if antivirus_fail + patch_fail == 0:
        print("No findings.")

    print()
    print("SECURITY OBSERVATIONS")

    for result in check_results:
        if result["status"] == "Unknown":
            print(f"{result["hostname"]} - {result["reason"]}")

    if antivirus_unknown + patch_unknown == 0:
        print("No observations.")

    print()
    print("EXCLUDED ENDPOINTS")

    if invalid_endpoints:
        print(invalid_endpoints)

    else:
        print("No endpoints excluded.")


main()





    


# Övergripande datastruktur och enhetens identitet
#def security_information_validation():



# Kollar fältet antivirus_enabled
#def antivirus_status_check():



# Kollar fältet critical_patch_pending_days
#def patch_pending_check():