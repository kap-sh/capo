"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberStatus``."""

from typing import Literal, TypeAlias, cast

PhoneNumberStatus: TypeAlias = Literal[
    "Cancelled",
    "PortinCancelRequested",
    "PortinInProgress",
    "AcquireInProgress",
    "AcquireFailed",
    "Unassigned",
    "Assigned",
    "ReleaseInProgress",
    "DeleteInProgress",
    "ReleaseFailed",
    "DeleteFailed",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> PhoneNumberStatus:
    return cast(PhoneNumberStatus, data)
