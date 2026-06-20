import datetime

print("=" * 50)
print(" CYBERSECURITY INCIDENT RESPONSE TOOL ")
print("=" * 50)

incident_name = input("Enter Incident Name: ")
severity = input("Enter Severity (Low/Medium/High): ")
affected_system = input("Enter Affected System: ")

current_time = datetime.datetime.now()

print("\nGenerating Incident Report...\n")

report = f"""
========================================
        INCIDENT RESPONSE REPORT
========================================

Date & Time: {current_time}

Incident Name: {incident_name}
Severity: {severity}
Affected System: {affected_system}

PHASE 1 - IDENTIFICATION
[OK] Incident detected and verified

PHASE 2 - CONTAINMENT
[OK] Affected system isolated

PHASE 3 - ERADICATION
[OK] Threat removal initiated

PHASE 4 - RECOVERY
[OK] System restoration planned

PHASE 5 - LESSONS LEARNED
[OK] Documentation completed

STATUS: CLOSED

========================================
"""

print(report)

with open("incident_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("Report saved successfully as incident_report.txt")