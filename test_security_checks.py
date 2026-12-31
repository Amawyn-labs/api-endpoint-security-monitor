import security_checks

# Saknad eller felaktig information
threshold = 3
testdata = {"hostname": "TestClient01", "antivirus_enabled": None, "critical_patch_pending_days": "fyra"}
    
antivirus_status, anti_reason = security_checks.check_antivirus_status(testdata)

patch_status, patch_reason = security_checks.check_patch_status(testdata, threshold)

assert antivirus_status == "Unknown"
print(anti_reason)
assert patch_status == "Unknown"
print(patch_reason)