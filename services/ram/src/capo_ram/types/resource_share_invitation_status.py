"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareInvitationStatus``."""

from typing import Literal, TypeAlias, cast

ResourceShareInvitationStatus: TypeAlias = Literal[
    "PENDING",
    "ACCEPTED",
    "REJECTED",
    "EXPIRED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceShareInvitationStatus:
    return cast(ResourceShareInvitationStatus, data)
