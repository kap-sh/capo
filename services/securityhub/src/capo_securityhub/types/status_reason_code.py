"""Generated from Smithy shape ``com.amazonaws.securityhub#StatusReasonCode``."""

from typing import Literal, TypeAlias, cast

StatusReasonCode: TypeAlias = Literal[
    "NO_AVAILABLE_CONFIGURATION_RECORDER",
    "MAXIMUM_NUMBER_OF_CONFIG_RULES_EXCEEDED",
    "NO_AVAILABLE_MULTICLOUD_CONNECTOR",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> StatusReasonCode:
    return cast(StatusReasonCode, data)
