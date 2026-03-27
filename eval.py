import json
from datetime import datetime  
from classifier import classify_payment
from dataset import payments


def run_eval():
    print(f"Running eval on {len(payments)} payments...\n")

    results = []
    correct_count = 0

    for payment in payments:
        result = classify_payment(payment)

        is_correct = payment["label"] == result["classification"]

        if is_correct:
            correct_count += 1

        # build a detailed result dictionary for this payment and add to results list
        # storing both claude_reason and actual_reason so we can compare when Claude fails
        results.append({
            "payment_id": payment["payment_id"],
            "expected": payment["label"],       # ground truth from our dataset
            "got": result["classification"],    # what Claude actually said
            "correct": is_correct,              # True or False
            "claude_reason": result["reason"],  # Claude's explanation
            "actual_reason": payment["reason"]  # correct explanation from dataset
        })

        status = "✓" if is_correct else "✗"
        print(f"{status} {payment['payment_id']} | Expected: {payment['label']} | Got: {result['classification']}")

    # calculate overall accuracy as a percentage
    accuracy = (correct_count / len(payments)) * 100

    print(f"\n{'='*50}")
    print(f"EVAL RESULTS")
    print(f"{'='*50}")
    print(f"Total payments:  {len(payments)}")
    print(f"Correct:         {correct_count}")
    print(f"Incorrect:       {len(payments) - correct_count}")
    print(f"Accuracy:        {accuracy:.1f}%")

    # break down accuracy by category so we know exactly where Claude is failing
    print(f"\nBreakdown by category:")
    for category in ["HARD_ERROR", "SEMANTIC_ERROR", "SUCCESS"]:
        # list comprehension — filters results to only payments in this category
        category_payments = [r for r in results if r["expected"] == category]

        # guard against empty category to prevent division by zero
        if category_payments:
            category_correct = sum(1 for r in category_payments if r["correct"])
            category_accuracy = (category_correct / len(category_payments)) * 100
            print(f"  {category}: {category_correct}/{len(category_payments)} ({category_accuracy:.1f}%)")

    # filter results to only failures for detailed inspection
    failures = [r for r in results if not r["correct"]]

    if failures:
        print(f"\nFailures:")
        for f in failures:
            # showing both claude_reason and actual_reason side by side
            # this tells us what rule Claude is missing or misapplying in the prompt
            print(f"\n  Payment:     {f['payment_id']}")
            print(f"  Expected:    {f['expected']}")
            print(f"  Got:         {f['got']}")
            print(f"  Claude said: {f['claude_reason']}")
            print(f"  Should be:   {f['actual_reason']}")
    else:
        print(f"\nNo failures. Perfect score.")

    # save results to a timestamped file so we preserve history across runs
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"eval_results_{timestamp}.json"

    with open(filename, "w") as f:
        json.dump({
            "total": len(payments),
            "correct": correct_count,
            "accuracy": accuracy,
            "results": results
        }, f, indent=2)

    print(f"\nFull results saved to {filename}")

    return results


if __name__ == "__main__":
    run_eval()