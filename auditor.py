from rules import SECURITY_RULES


def audit_config(config):
    results = []

    for setting, rule in SECURITY_RULES.items():
        actual = config.get(setting)
        expected = rule["expected"]

        passed = (
            setting in config
            and type(actual) is type(expected)
            and actual == expected
        )

        results.append({
            "name": rule["name"],
            "setting": setting,
            "expected": expected,
            "actual": actual,
            "severity": rule["severity"],
            "passed": passed,
            "recommendation": rule["recommendation"]
        })

    return results