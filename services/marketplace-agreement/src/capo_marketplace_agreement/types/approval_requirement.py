"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ApprovalRequirement``."""

from typing import Literal, TypeAlias, cast

ApprovalRequirement: TypeAlias = Literal[
    "REQUIRED",
    "NOT_REQUIRED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ApprovalRequirement:
    return cast(ApprovalRequirement, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ApprovalRequirement:
    return cast(ApprovalRequirement, data)
