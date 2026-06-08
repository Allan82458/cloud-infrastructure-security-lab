import yaml
from pathlib import Path

def main():
    data = yaml.safe_load(Path("labs/firewall_rule_audit.yaml").read_text())
    high_risk = [rule for rule in data["rules"] if rule.get("risk") == "high"]
    print("Firewall Audit Summary")
    print("======================")
    print(f"Total rules: {len(data['rules'])}")
    print(f"High-risk rules: {len(high_risk)}")
    for rule in high_risk:
        print(f"- {rule['id']} exposes port {rule['port']} to {rule['source']}")

if __name__ == "__main__":
    main()
