"""Generated from Smithy shape ``com.amazonaws.lakeformation#RLSPolicyStatusReason``."""

from typing import Literal, TypeAlias, cast

RLSPolicyStatusReason: TypeAlias = Literal[
    "REFERENCED_UDF_DELETED",
    "REFERENCED_LOOKUP_TABLE_DELETED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RLSPolicyStatusReason:
    return cast(RLSPolicyStatusReason, data)
