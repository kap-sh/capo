"""Generated from Smithy shape ``com.amazonaws.ssmsap#ConfigurationCheckOperationListingMode``."""

from typing import Literal, TypeAlias

ConfigurationCheckOperationListingMode: TypeAlias = Literal[
    "ALL_OPERATIONS",
    "LATEST_PER_CHECK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurationCheckOperationListingMode) -> str:
    return value
