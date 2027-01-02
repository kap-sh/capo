"""Generated from Smithy shape ``com.amazonaws.devopsagent#ApprovalActionType``."""

from typing import Literal, TypeAlias

"""<p>The action to take on an approval request — APPROVED or REJECTED.</p>"""
ApprovalActionType: TypeAlias = Literal[
    "APPROVED",
    "REJECTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApprovalActionType) -> str:
    return value
