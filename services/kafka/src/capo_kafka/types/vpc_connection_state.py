"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnectionState``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of a VPC connection.</p>"""
VpcConnectionState: TypeAlias = Literal[
    "CREATING",
    "AVAILABLE",
    "INACTIVE",
    "DEACTIVATING",
    "DELETING",
    "FAILED",
    "REJECTED",
    "REJECTING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> VpcConnectionState:
    return cast(VpcConnectionState, data)
