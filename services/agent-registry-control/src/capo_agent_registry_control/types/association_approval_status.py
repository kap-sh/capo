"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociationApprovalStatus``."""

from typing import Literal, TypeAlias

"""<p>A curator's decision on a publisher association: <code>APPROVED</code> or <code>REJECTED</code>.</p>"""
AssociationApprovalStatus: TypeAlias = Literal[
    "APPROVED",
    "REJECTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociationApprovalStatus) -> str:
    return value
