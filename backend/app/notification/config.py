# Notification Rules Configuration
# Maps case types to a list of recipient emails.
# In a real system, this might be stored in the database.

NOTIFICATION_RULES = {
    "WBAS Audit": [
        "audit-team@example.com",
        "compliance-officer@example.com"
    ],
    "NC": [
        "remediation-team@example.com",
        "legal@example.com"
    ],
    "CD": [
        "executive-directors@example.com",
        "legal@example.com"
    ],
    "Unknown": [
        "triage-team@example.com"
    ]
}

# Priority-based overrides or additional recipients
PRIORITY_RULES = {
    "high": ["urgent-alerts@example.com"],
    "critical": ["urgent-alerts@example.com", "management@example.com"]
}
