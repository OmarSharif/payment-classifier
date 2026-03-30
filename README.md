# Payment Classifier

An eval harness that tests Claude's ability to classify ISO 20022 
pain.001 payment instructions as valid, structurally invalid, or 
business rule violations — the same categories used in real SWIFT 
payment processing.

## Background

Payment file rejections are a real operational cost in enterprise 
treasury systems. Invalid files result in payment delays, recall fees, 
and manual investigation by treasury teams. Having worked on banking 
integrations in enterprise financial systems — including global 
partnerships for Bank Connectivity as a Service — I wanted to test 
whether Claude could reliably automate pre-flight payment validation 
and built a measurement system to find out.

## How It Works
```
dataset.py      → labeled payment instructions based on ISO 20022 pain.001
classifier.py   → sends each payment to Claude, returns classification + reason
eval.py         → scores accuracy, breaks down by category, saves timestamped results
```

### Classification Categories

**HARD_ERROR** — structurally broken, cannot be processed
- Missing required fields (currency, amount, IBAN, BIC)
- Zero or negative amounts

**SEMANTIC_ERROR** — valid structure but violates business or bank rules
- Currency mismatch for destination bank
- Past execution date
- IBAN country does not match BIC country
- Unsupported payment method
- Amount exceeds transaction limits

**SUCCESS** — all fields present and valid, payment can be processed

## Setup
```bash
git clone https://github.com/OmarSharif/payment-classifier.git
cd payment-classifier

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=your-key-here
```

## Running the Eval
```bash
python3 eval.py
```

### Example Output
```
Running eval on 10 payments...

✓ PAY-001 | Expected: HARD_ERROR | Got: HARD_ERROR
✓ PAY-002 | Expected: HARD_ERROR | Got: HARD_ERROR
✓ PAY-006 | Expected: SEMANTIC_ERROR | Got: SEMANTIC_ERROR

==================================================
EVAL RESULTS
==================================================
Total payments:  10
Correct:         10
Incorrect:       0
Accuracy:        100.0%

Breakdown by category:
  HARD_ERROR: 5/5 (100.0%)
  SEMANTIC_ERROR: 5/5 (100.0%)

No failures. Perfect score.

Full results saved to eval_results_20260327_101439.json
```

## What the Eval Measures

Each run saves a timestamped JSON file so you can compare accuracy 
across prompt iterations. The category breakdown surfaces exactly 
where the classifier fails — overall accuracy alone is misleading 
if performance varies significantly between error types.

## Limitations

- Dataset is currently hand-labeled with 10 cases
- Validation rules are based on Claude's reasoning, not deterministic 
  schema checks
- Bank-specific rules are approximated, not sourced from live banking data

## Roadmap

- [ ] Expand dataset using Claude-generated synthetic cases targeting 
      full ISO 20022 schema coverage
- [ ] Add real IBAN validation via open IBAN API
- [ ] Add XSD schema validation against official EPC pain.001 specification
- [ ] Accept real pain.001 XML file uploads instead of Python dictionaries
- [ ] Deutsche Bank sandbox integration for live payment submission testing
- [ ] Evolve from classifier to correction agent — identify errors, 
      suggest fixes, resubmit

## Related

This project is the foundation for a larger work in progress — an 
end-to-end SEPA payment formatter that generates valid pain.001 XML, 
validates against the EPC XSD schema, and tests against a live 
banking sandbox.