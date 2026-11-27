from stellar_sdk import Server
from typing import List
from models.blockchain import BlockchainOperation
from adapters.stellar.normalizer import StellarNormalizer

class StellarClient:
    def __init__(self, horizon_url: str = "https://horizon-testnet.stellar.org"):
        self.server = Server(horizon_url=horizon_url)
        self.normalizer = StellarNormalizer()

    def get_account_operations(self, account_id: str, limit: int = 10) -> List[BlockchainOperation]:
        try:
            operations = self.server.operations().for_account(account_id).limit(limit).call()
            normalized_ops = []
            for op in operations['_embedded']['records']:
                if op['type'] in ['payment', 'create_account', 'path_payment_strict_send', 'path_payment_strict_receive']:
                    normalized = self.normalizer.normalize(op)
                    if normalized:
                        normalized_ops.append(normalized)
            return normalized_ops
        except Exception as e:
            print(f"Error conectando a Stellar: {e}")
            return []
