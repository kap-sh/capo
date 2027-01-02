"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#BuyerApprovalStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The buyer approval status of the current version of a payment intent.</p>"""
BuyerApprovalStatus: TypeAlias = Literal[
    "BUYER_APPROVAL_REQUIRED",
    "BUYER_APPROVAL_IN_PROGRESS",
    "BUYER_APPROVAL_CONFIRMED",
    "BUYER_APPROVAL_REJECTED",
    "BUYER_APPROVAL_EXPIRED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> BuyerApprovalStatus:
    return cast(BuyerApprovalStatus, data)
