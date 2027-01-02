"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseLicenseModel``."""

from typing import Literal, TypeAlias

SseLicenseModel: TypeAlias = Literal[
    "BRING_YOUR_OWN_LICENSE",
    "AWS_MARKETPLACE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SseLicenseModel) -> str:
    return value
