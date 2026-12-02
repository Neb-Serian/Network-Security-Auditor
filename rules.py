SECURITY_RULES = {
    "remote_access": {
        "name": "Secure Remote Access",
        "expected": "ssh",
        "severity": "High",
        "recommendation": "Disable Telnet and use SSH."
    },
    "snmp_version": {
        "name": "SNMP Version",
        "expected": "3",
        "severity": "High",
        "recommendation": "Use SNMPv3 with authentication and encryption."
    },
    "password_storage": {
        "name": "Password Storage",
        "expected": "hashed",
        "severity": "High",
        "recommendation": "Use secure password hashing."
    },
    "logging": {
        "name": "Security Logging",
        "expected": True,
        "severity": "Medium",
        "recommendation": "Enable security logging."
    },
    "unused_ports_enabled": {
        "name": "Unused Network Ports",
        "expected": False,
        "severity": "Medium",
        "recommendation": "Disable unused network ports."
    },
    "mfa_enabled": {
        "name": "Multi-Factor Authentication",
        "expected": True,
        "severity": "High",
        "recommendation": "Enable MFA for administrative access."
    },
    "shared_admin_accounts": {
        "name": "Shared Administrator Accounts",
        "expected": False,
        "severity": "High",
        "recommendation": "Use individual administrator accounts."
    },
    "default_access_policy": {
        "name": "Default Access Policy",
        "expected": "deny",
        "severity": "High",
        "recommendation": "Deny access unless explicitly authorized."
    }
}