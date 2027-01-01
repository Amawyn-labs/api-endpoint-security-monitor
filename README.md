# Endpoint Security Monitor

Ett Pythonbaserat verktyg för automatiserad säkerhetsövervakning av klientdatorer med hjälp av simulerade API-data. Verktyget kontrollerar antivirusstatus och väntande kritiska uppdateringar för endpoints.


## Installation

Python krävs. Installera projektets beroenden:
```
python -m pip install -r requirements.txt
```
## Körning

Starta den lokala HTTP-servern från projektmappen:
```
python -m http.server 8000 --bind 127.0.0.1 --directory api_data
```
Starta programmet i en separat terminal:
```
python main.py
```
API-adress och tröskelvärde anges i config.json.

## Testning

Kör de automatiserade testerna:
```
python test_security_checks.py
```
Vid en misslyckad assertion genereras ett AssertionError.

## Begränsningar

- Programmet använder simulerade API-data och är inte integrerat med ett verkligt säkerhetssystem.
- Endast antivirusskyddsstatus och väntande kritiska säkerhetsuppdateringar kontrolleras.
- Analysen startas manuellt och resultatet presenteras i terminalen.
- Programmet kan endast identifiera säkerhetsåtgärder. Inga automatiska åtgärder vidtas.
- Programmet accepterar i nuläget en tom lista från API:t. Inga säkerhetskontroller genomförs, men en rapport med noll analyserade endpoints skrivs ut utan någon särskild varning.

