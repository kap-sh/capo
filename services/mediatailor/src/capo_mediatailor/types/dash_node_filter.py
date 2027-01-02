"""Generated from Smithy shape ``com.amazonaws.mediatailor#DashNodeFilter``."""

from typing import Literal, TypeAlias, cast

DashNodeFilter: TypeAlias = Literal[
    "EVENT_SCTE_35_BINARY",
    "EVENT_SCTE_35_SPLICE_INFO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DashNodeFilter) -> str:
    return value


def _deserialize_json(data: str) -> DashNodeFilter:
    return cast(DashNodeFilter, data)
