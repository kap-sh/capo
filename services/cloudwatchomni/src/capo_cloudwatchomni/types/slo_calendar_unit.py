"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloCalendarUnit``."""

from typing import Literal, TypeAlias, cast

"""The calendar unit of an SLO window."""
SloCalendarUnit: TypeAlias = Literal[
    "WEEK",
    "MONTH",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloCalendarUnit) -> str:
    return value


def _deserialize_cbor(data: str) -> SloCalendarUnit:
    return cast(SloCalendarUnit, data)
