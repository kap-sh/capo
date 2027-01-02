"""Generated from Smithy shape ``com.amazonaws.inspector2#CisScanConfigurationsSortBy``."""

from typing import Literal, TypeAlias

CisScanConfigurationsSortBy: TypeAlias = Literal[
    "SCAN_NAME",
    "SCAN_CONFIGURATION_ARN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisScanConfigurationsSortBy) -> str:
    return value
