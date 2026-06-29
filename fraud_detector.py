import os
from typing import Dict, Any, Optional

class CommerceFraudDetectorClient:
    """
    Production-grade risk engine that evaluates transactional metadata, billing/shipping locations,
    and domain anomalies to flag fraud indices before payment gateways execute.
    """
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("FRAUD_API_KEY")

    def audit_transaction(self, order: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs transaction verification rules and calculates risk percentages.
        """
        score = 0
        triggers = []

        total_amount = float(order.get("total_amount", 0.0))
        email = order.get("email", "").lower().strip()
        ip_country = order.get("ip_country", "").upper().strip()
        
        billing = order.get("billing_address", {})
        shipping = order.get("shipping_address", {})
        bill_country = billing.get("country", "").upper().strip()
        ship_country = shipping.get("country", "").upper().strip()

        # Rule 1: Billing and Shipping country mismatch
        if bill_country and ship_country and bill_country != ship_country:
            score += 25
            triggers.append("Billing country does not match shipping country.")

        # Rule 2: IP country and Billing country mismatch
        if ip_country and bill_country and ip_country != bill_country:
            score += 20
            triggers.append("IP request country does not match card billing country.")

        # Rule 3: High-risk disposable email domains
        disposable_domains = ["tempmail.com", "throwaway.com", "mailinator.com", "yopmail.com"]
        email_domain = email.split("@")[-1] if "@" in email else ""
        if email_domain in disposable_domains:
            score += 40
            triggers.append(f"Disposable or high-risk email domain detected: {email_domain}")

        # Rule 4: High transaction value audit
        if total_amount > 1000.0:
            score += 15
            triggers.append(f"High-value order (${total_amount:.2f}) exceeding standard limits.")

        # Cap score at 100
        score = min(100, score)

        # Resolution decisions
        if score >= 60:
            rec = "block"
        elif score >= 25:
            rec = "review"
        else:
            rec = "approve"

        return {
            "fraud_risk_score": score,
            "risk_triggers": triggers,
            "action_recommendation": rec
        }
