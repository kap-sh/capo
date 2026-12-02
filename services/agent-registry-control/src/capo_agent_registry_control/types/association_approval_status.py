"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociationApprovalStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>A curator's decision on a publisher association: <code>APPROVED</code> or <code>REJECTED</code>.</p>"""
AssociationApprovalStatus: TypeAlias = Literal[
    "APPROVED",
    "REJECTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AssociationApprovalStatus) -> str:
    return value


def deserialize_json(data: str) -> AssociationApprovalStatus:
    return cast(AssociationApprovalStatus, data)
