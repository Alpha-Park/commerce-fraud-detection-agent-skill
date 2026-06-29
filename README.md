# Commerce Transaction Fraud Detection Agent Skill

This repository contains the **Commerce Transaction Fraud Detection Agent Skill** — an agent configuration skill config (`skill.json`), a production-ready Python SDK client (`fraud_detector.py`), and executable verification tests. It is designed to audit payment transactions for indicators of billing/shipping address mismatches, high-risk email domains, request country anomalies, and order value thresholds.

---

## 🚀 Capabilities

* **Anomaly Multi-Scoring:** Weight-calculates multiple risk factors to score checkout safety (0-100).
* **Disposable Email Filters:** Instantly identifies disposable email providers.
* **Auto-Action Resolutions:** Categorizes orders into automatic status paths: `approve`, `review`, or `block`.

---

## 🛠️ Setup & Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 SDK Usage Reference

```python
from fraud_detector import CommerceFraudDetectorClient

client = CommerceFraudDetectorClient()

result = client.audit_transaction(
    order={
        "order_id": "ORD-001",
        "total_amount": 1200,
        "email": "user@tempmail.com",
        "ip_country": "US",
        "billing_address": {"country": "US"},
        "shipping_address": {"country": "US"}
    }
)

print(f"Risk Score: {result['fraud_risk_score']}")
print(f"Recommendation: {result['action_recommendation']}")
```

---

## 📜 License
This project is licensed under the MIT License.
