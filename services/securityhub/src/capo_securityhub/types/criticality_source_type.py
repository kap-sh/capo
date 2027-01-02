"""Generated from Smithy shape ``com.amazonaws.securityhub#CriticalitySourceType``."""

from typing import Literal, TypeAlias, cast

CriticalitySourceType: TypeAlias = Literal[
    "AutomationRule",
    "ResourceName",
    "TagInference",
    "CloudWatchTelemetryInference",
    "InstalledSoftwareAndPackageInference",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CriticalitySourceType:
    return cast(CriticalitySourceType, data)
