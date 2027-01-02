"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloWeekDay``."""

from typing import Literal, TypeAlias, cast

"""A day of the week."""
SloWeekDay: TypeAlias = Literal[
    "MONDAY",
    "TUESDAY",
    "WEDNESDAY",
    "THURSDAY",
    "FRIDAY",
    "SATURDAY",
    "SUNDAY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloWeekDay) -> str:
    return value


def _deserialize_cbor(data: str) -> SloWeekDay:
    return cast(SloWeekDay, data)
