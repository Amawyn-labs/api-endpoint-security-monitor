
def check_antivirus_status(endpoint):
    if "antivirus_enabled" not in endpoint:
        antivirus_status = "Unknown"
        reason = "Missing antivirus information: Required field missing."
        return antivirus_status, reason

    if endpoint["antivirus_enabled"] is None:
        antivirus_status = "Unknown"
        reason = "Antivirus status is unknown: No value."
        return antivirus_status, reason
        
    if not isinstance(endpoint["antivirus_enabled"], bool):
        antivirus_status = "Unknown"
        reason = "Invalid antivirus information: Expected a boolean."
        return antivirus_status, reason

    if endpoint["antivirus_enabled"]:
        antivirus_status = "Pass"
        reason = "Antivirus is enabled."
        return antivirus_status, reason
    else:
        antivirus_status = "Fail"
        reason = "Antivirus is disabled."
        return antivirus_status, reason


