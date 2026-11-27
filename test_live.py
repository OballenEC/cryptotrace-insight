from adapters.stellar.client import StellarClient
import json

# Usamos una cuenta pública conocida de la Testnet de Stellar (Stellar Development Foundation)
TEST_ACCOUNT = "GBRPYHIL2CI3FNQ4BXLFMNDLFJUNPU2HY3ZMFSHONUCEOASW7QC7OX2H"

print(f"Consultando operaciones para: {TEST_ACCOUNT}...\n")
client = StellarClient() # Por defecto usa Testnet
ops = client.get_account_operations(TEST_ACCOUNT, limit=3)

if not ops:
    print("No se encontraron operaciones (puede que la cuenta no tenga actividad reciente).")
else:
    for i, op in enumerate(ops, 1):
        print(f"--- Operación {i} ---")
        print(f"Hash: {op.transaction_hash}")
        print(f"Tipo: {op.operation_type}")
        print(f"De: {op.source_account}")
        print(f"Para: {op.destination_account}")
        print(f"Monto: {op.amount} {op.asset_code}")
        print(f"Ledger: {op.ledger_sequence}\n")
