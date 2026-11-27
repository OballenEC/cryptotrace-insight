from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class BlockchainOperation:
    network: str
    transaction_hash: str
    operation_id: str
    source_account: str
    destination_account: Optional[str]
    asset_code: Optional[str]
    asset_issuer: Optional[str]
    amount: Optional[float]
    timestamp: datetime
    ledger_sequence: int
    operation_type: str
    data_source: str = "horizon"

    def to_dict(self):
        return self.__dict__
