"""Generated from Smithy shape ``com.amazonaws.eks#CapabilityIssueCode``."""

from typing import Literal, TypeAlias, cast

CapabilityIssueCode: TypeAlias = Literal[
    "AccessDenied",
    "ClusterUnreachable",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CapabilityIssueCode:
    return cast(CapabilityIssueCode, data)
