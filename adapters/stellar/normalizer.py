from models.blockchain import BlockchainOperation
from datetime import datetime

class StellarNormalizer:
    def normalize(self, raw_op: dict) -> BlockchainOperation:
        destination = raw_op.get('to') or raw_op.get('destination')
        source = raw_op.get('from') or raw_op.get('source_account')
        
        asset_code = raw_op.get('asset_code', 'XLM')
        asset_issuer = raw_op.get('asset_issuer', 'native')

        amount = raw_op.get('amount')
        amount_float = float(amount) if amount else None

        return BlockchainOperation(
            network="stellar",
            transaction_hash=raw_op.get('transaction_hash', ''),
            operation_id=str(raw_op.get('id', '')),
            source_account=source,
            destination_account=destination,
            asset_code=asset_code,
            asset_issuer=asset_issuer,
            amount=amount_float,
            timestamp=datetime.fromisoformat(raw_op['created_at'].replace('Z', '+00:00')),
            ledger_sequence=raw_op.get('ledger', 0),
            operation_type=raw_op.get('type'),
            data_source="horizon"
        )
