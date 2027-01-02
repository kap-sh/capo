"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ReportType``."""

from typing import Literal, TypeAlias, cast

ReportType: TypeAlias = Literal[
    "FAILURE_MODE",
    "TESTING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReportType) -> str:
    return value


def _deserialize_json(data: str) -> ReportType:
    return cast(ReportType, data)
