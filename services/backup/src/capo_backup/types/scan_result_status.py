"""Generated from Smithy shape ``com.amazonaws.backup#ScanResultStatus``."""

from typing import Literal, TypeAlias, cast

ScanResultStatus: TypeAlias = Literal[
    "NO_THREATS_FOUND",
    "THREATS_FOUND",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScanResultStatus) -> str:
    return value


def _deserialize_json(data: str) -> ScanResultStatus:
    return cast(ScanResultStatus, data)
