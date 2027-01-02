"""Generated from Smithy shape ``com.amazonaws.appflow#PrivateConnectionProvisioningStatus``."""

from typing import Literal, TypeAlias, cast

PrivateConnectionProvisioningStatus: TypeAlias = Literal[
    "FAILED",
    "PENDING",
    "CREATED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PrivateConnectionProvisioningStatus:
    return cast(PrivateConnectionProvisioningStatus, data)
