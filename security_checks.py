
# SC01 - Antivirusstatuscheck

def check_antivirus_status(endpoint):
    if "antivirus_enabled" not in endpoint:
        antivirus_status = "Unknown"
        reason = "Missing antivirus information: Required field missing."
        return antivirus_status, reason

    if endpoint["antivirus_enabled"] is None:
        antivirus_status = "Unknown"
        reason = "Antivirus status is missing value."
        return antivirus_status, reason
        
    if not isinstance(endpoint["antivirus_enabled"], bool):
        antivirus_status = "Unknown"
        reason = "Invalid antivirus information: Expected a boolean."
        return antivirus_status, reason

    if not endpoint["antivirus_enabled"]:
        antivirus_status = "FAIL"
        reason = "Antivirus is disabled."
        return antivirus_status, reason
    
    else:
        antivirus_status = "PASS"
        reason = "Antivirus is enabled."
        return antivirus_status, reason


# SC02 - Kontroll av kritiska uppdateringar

def check_patch_status(endpoint, threshold):
    if "critical_patch_pending_days" not in endpoint:
        critical_patch_status = "Unknown"
        reason = "Missing Critical patch status information: Required field missing."
        return critical_patch_status, reason

    if endpoint["critical_patch_pending_days"] is None:
        critical_patch_status = "Unknown"
        reason = "Critical patch status is missing value."
        return critical_patch_status, reason

    # isinstance accepterar bool som int, därför används type() istället.
    if type(endpoint["critical_patch_pending_days"]) is not int:
        critical_patch_status = "Unknown"
        reason = "Invalid critical patch information: Expected an integer."  
        return critical_patch_status, reason

    if endpoint["critical_patch_pending_days"] < 0:
        critical_patch_status = "Unknown"
        reason = "Critical patch pending days cannot be negative."
        return critical_patch_status, reason

    if endpoint["critical_patch_pending_days"] >= threshold:
        critical_patch_status = "Fail"
        reason = f"Critical patch pending for {endpoint["critical_patch_pending_days"]} days."
        return critical_patch_status, reason

    else:
        critical_patch_status = "Pass"
        reason = "Critical patch status is compliant."
        return critical_patch_status, reason
   

endpoint = {"critical_patch_pending_days": None}
threshold = 3

result = check_patch_status(endpoint, threshold)
print(result)