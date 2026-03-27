import anthropic
import json
from dotenv import load_dotenv
from dataset import payments

load_dotenv()

client = anthropic.Anthropic()

def classify_payment(payment):
    # Remove the label and reason before sending to Claude
    payment_to_classify = {k: v for k, v in payment.items() 
                          if k not in ["label", "reason"]}
    
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        system="""You are a payment validation expert specializing in ISO 20022 
pain.001 payment files. When given a payment instruction, classify it as exactly 
one of these three categories:

HARD_ERROR - structurally broken, cannot be processed at all
Examples: missing currency, zero or negative amount, missing IBAN, missing BIC

SEMANTIC_ERROR - valid structure but violates business or bank rules
Examples: currency mismatch for destination bank, past execution date, 
IBAN country does not match BIC country, unsupported payment method,
amount exceeds transaction limits

SUCCESS - all fields present and valid, payment can be processed

Respond only in this exact JSON format with no other text:
{
    "classification": "HARD_ERROR" or "SEMANTIC_ERROR" or "SUCCESS",
    "reason": "one sentence explanation"
}""",
        messages=[
            {
                "role": "user",
                "content": f"Classify this payment:\n{json.dumps(payment_to_classify, indent=2)}"
            },
            {
                "role": "assistant",
                "content": "{"
            }
        ]
    )
    
    response_text = message.content[0].text
    
    # reconstruct full JSON - we prefilled the opening brace. Stripping any un accounted for whitespace after }
    cleaned = ("{" + response_text).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {
            "classification": "PARSE_ERROR",
            "reason": f"Claude returned unparseable response: {response_text}"
    }


def run_classifier():
    print(f"Running classifier on {len(payments)} payments...\n")
    
    results = []
    for payment in payments:
        result = classify_payment(payment)
        results.append({
            "payment_id": payment["payment_id"],
            "expected": payment["label"],
            "got": result["classification"],
            "correct": payment["label"] == result["classification"],
            "claude_reason": result["reason"],
            "actual_reason": payment["reason"]
        })
        
        status = "✓" if results[-1]["correct"] else "✗"
        print(f"{status} {payment['payment_id']} | Expected: {payment['label']} | Got: {result['classification']}")
    
    return results


if __name__ == "__main__":
    run_classifier()