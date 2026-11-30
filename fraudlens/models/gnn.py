"""GraphSAGE over the account graph to detect mule accounts in fraud rings (PyTorch Geometric).

Nodes are accounts. Edges join accounts that (a) used the same device or (b) exchanged a transfer. The node task is
"is this account a money mule". An identical MLP on the same node features with no edges is the ablation, which
measures what the graph structure itself adds.
"""

from __future__ import annotations

import pandas as pd
from torch import nn
from torch_geometric.data import Data


def build_graph(tables: dict) -> tuple[Data, pd.DataFrame]:
    raise NotImplementedError("Implementation not included in the public scaffold.")


class SAGE(nn.Module):
    def __init__(self, d_in, h=64, use_graph=True):
        raise NotImplementedError("Implementation not included in the public scaffold.")

    def forward(self, x, ei):
        raise NotImplementedError("Implementation not included in the public scaffold.")


def _masks(n, y, seed):
    raise NotImplementedError("Implementation not included in the public scaffold.")


def fit_eval(data: Data, use_graph: bool, seed: int, epochs: int = 200) -> dict:
    raise NotImplementedError("Implementation not included in the public scaffold.")
