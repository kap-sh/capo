"""Generated from Smithy shape ``com.amazonaws.guardduty#FeatureStatus``."""

from typing import Literal, TypeAlias, cast

FeatureStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeatureStatus) -> str:
    return value


def _deserialize_json(data: str) -> FeatureStatus:
    return cast(FeatureStatus, data)
