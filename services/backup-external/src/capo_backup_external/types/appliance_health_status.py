"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceHealthStatus``."""

from typing import Literal, TypeAlias, cast

ApplianceHealthStatus: TypeAlias = Literal[
    "UNKNOWN",
    "HEALTHY",
    "WARNING",
    "CRITICAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplianceHealthStatus) -> str:
    return value


def deserialize_json(data: str) -> ApplianceHealthStatus:
    return cast(ApplianceHealthStatus, data)
