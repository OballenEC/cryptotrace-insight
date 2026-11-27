import networkx as nx
from typing import List
from models.blockchain import BlockchainOperation

class GraphEngine:
    def __init__(self):
        self.graph = nx.DiGraph()

    def build_graph(self, operations: List[BlockchainOperation]):
        for op in operations:
            if op.source_account and op.destination_account:
                # Agregamos el nodo origen si no existe
                if not self.graph.has_node(op.source_account):
                    self.graph.add_node(op.source_account, label=op.source_account[:8]+"...")
                
                # Agregamos el nodo destino
                if not self.graph.has_node(op.destination_account):
                    self.graph.add_node(op.destination_account, label=op.destination_account[:8]+"...")

                # Agregamos la arista (transferencia)
                self.graph.add_edge(
                    op.source_account, 
                    op.destination_account, 
                    amount=op.amount, 
                    asset=op.asset_code, 
                    hash=op.transaction_hash
                )
        return self.graph
