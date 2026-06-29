import sys
import json
from fraud_detector import CommerceFraudDetectorClient

def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        
    print("=== Commerce Fraud Detection Agent Verification ===")
    client = CommerceFraudDetectorClient()

    # Scenario A: High Risk Order
    print("\n--- Scenario A: Evaluating High-Risk Order ---")
    order_a = {
        "order_id": "ORD-FRAUD-991",
        "total_amount": 1250.00,
        "email": "hacker@tempmail.com",
        "ip_country": "RU",
        "billing_address": {"country": "US"},
        "shipping_address": {"country": "UA"}
    }
    result_a = client.audit_transaction(order_a)
    print(json.dumps(result_a, indent=2))

    # Scenario B: Low Risk Order
    print("\n--- Scenario B: Evaluating Low-Risk Order ---")
    order_b = {
        "order_id": "ORD-SAFE-102",
        "total_amount": 89.00,
        "email": "customer@gmail.com",
        "ip_country": "US",
        "billing_address": {"country": "US"},
        "shipping_address": {"country": "US"}
    }
    result_b = client.audit_transaction(order_b)
    print(json.dumps(result_b, indent=2))

if __name__ == "__main__":
    main()
