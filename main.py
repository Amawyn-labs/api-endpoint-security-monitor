import api_client
import config_loader
    
# python -m http.server 8000 --bind 127.0.0.1 --directory api_data
# ctrl + c

def main():
    # Läs in inställningar från config  
    config_data = config_loader.load_config()

    # Kontrollera om filen kunde läsas in
    if config_data is None:
        print("Configuration loading failed.")
        return

    # Kontrollera om konfigurationerna är giltiga
    if not config_loader.validate_config(config_data):
        print("Invalid configuration.")
        return
    
    # Tilldela värdet från configdatan till en variabel
    url = config_data["api_url"]

    # Läs in säkerhetsdatan och spara i en variabel
    result = api_client.collect_security_information(url)

    # Kontrollera om datainsamlingen misslyckades.
    if result is None:
        print("Security analysis aborted.")
        return
    
    print("Analysis commenced.")
    

main()






    


# Övergripande datastruktur och enhetens identitet
#def security_information_validation():



# Kollar fältet antivirus_enabled
#def antivirus_status_check():



# Kollar fältet critical_patch_pending_days
#def patch_pending_check():