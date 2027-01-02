"""Generated from Smithy shape ``com.amazonaws.lakeformation#RLSPolicyStatus``."""

from typing import Literal, TypeAlias, cast

RLSPolicyStatus: TypeAlias = Literal[
    "VALID",
    "INVALID",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RLSPolicyStatus:
    return cast(RLSPolicyStatus, data)
