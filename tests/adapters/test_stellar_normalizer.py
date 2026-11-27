import pytest
from adapters.stellar.normalizer import StellarNormalizer

def test_normalize_payment():
    normalizer = StellarNormalizer()
    raw_op = {
        "id": "12345",
        "transaction_hash": "abc123hash",
        "source_account": "G_SOURCE_ACCOUNT",
        "type": "payment",
        "to": "G_DEST_ACCOUNT",
        "asset_code": "USDC",
        "asset_issuer": "G_ISSUER",
        "amount": "100.50",
        "created_at": "2026-11-27T14:00:00Z",
        "ledger": 123456
    }
    result = normalizer.normalize(raw_op)
    assert result.network == "stellar"
    assert result.amount == 100.50
    assert result.destination_account == "G_DEST_ACCOUNT"
    assert result.asset_code == "USDC"

def test_normalize_missing_fields():
    normalizer = StellarNormalizer()
    raw_op = {
        "id": "999",
        "transaction_hash": "def456",
        "source_account": "G_SRC",
        "type": "create_account",
        "created_at": "2026-11-27T14:00:00Z",
        "ledger": 111
    }
    result = normalizer.normalize(raw_op)
    assert result.asset_code == "XLM"
    assert result.amount is None
