payments = [
    # ── HARD ERRORS ──────────────────────────────────────────
    {
        "payment_id": "PAY-001",
        "amount": 15000.00,
        "currency": "",          # missing currency
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "HARD_ERROR",
        "reason": "Currency field is missing"
    },
    {
        "payment_id": "PAY-002",
        "amount": 0,             # zero amount
        "currency": "USD",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "HARD_ERROR",
        "reason": "Amount is zero"
    },
    {
        "payment_id": "PAY-003",
        "amount": 5000.00,
        "currency": "EUR",
        "sender_iban": "",       # missing sender IBAN
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "HARD_ERROR",
        "reason": "Sender IBAN is missing"
    },
    {
        "payment_id": "PAY-004",
        "amount": 8000.00,
        "currency": "GBP",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "",     # missing receiver IBAN
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "HARD_ERROR",
        "reason": "Receiver IBAN is missing"
    },
    {
        "payment_id": "PAY-005",
        "amount": 12000.00,
        "currency": "USD",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "",        # missing sender BIC
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "HARD_ERROR",
        "reason": "Sender BIC is missing"
    },

    # ── SEMANTIC ERRORS ───────────────────────────────────────
    {
        "payment_id": "PAY-006",
        "amount": 25000.00,
        "currency": "USD",       # USD routed to French bank expecting EUR
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",  # French bank
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "SEMANTIC_ERROR",
        "reason": "USD payment routed to French bank that expects EUR"
    },
    {
        "payment_id": "PAY-007",
        "amount": 3000.00,
        "currency": "EUR",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-01-01",  # past date
        "payment_method": "TRF",
        "label": "SEMANTIC_ERROR",
        "reason": "Execution date is in the past"
    },
    {
        "payment_id": "PAY-008",
        "amount": 999999999.00,  # exceeds bank transaction limit
        "currency": "EUR",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "SEMANTIC_ERROR",
        "reason": "Amount exceeds maximum transaction limit"
    },
    {
        "payment_id": "PAY-009",
        "amount": 7500.00,
        "currency": "EUR",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "DE89370400440532013000",  # German IBAN
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",  # French BIC - mismatch with German IBAN
        "execution_date": "2024-04-01",
        "payment_method": "TRF",
        "label": "SEMANTIC_ERROR",
        "reason": "Receiver IBAN country (DE) does not match receiver BIC country (FR)"
    },
    {
        "payment_id": "PAY-010",
        "amount": 4500.00,
        "currency": "EUR",
        "sender_iban": "GB29NWBK60161331926819",
        "receiver_iban": "FR7630006000011234567890189",
        "sender_bic": "CHASUS33",
        "receiver_bic": "BNPAFRPP",
        "execution_date": "2024-04-01",
        "payment_method": "INVALID_METHOD",  # unsupported payment method
        "label": "SEMANTIC_ERROR",
        "reason": "Payment method INVALID_METHOD is not supported"
    },
]