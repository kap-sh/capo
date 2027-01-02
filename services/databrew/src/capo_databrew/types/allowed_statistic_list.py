"""Generated from Smithy shape ``com.amazonaws.databrew#AllowedStatisticList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.allowed_statistics

AllowedStatisticList: TypeAlias = list[
    "capo_databrew.types.allowed_statistics.AllowedStatistics"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedStatisticList) -> list:
    import capo_databrew.types.allowed_statistics

    out: list = []
    for item in value:
        out.append(capo_databrew.types.allowed_statistics._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AllowedStatisticList:
    import capo_databrew.types.allowed_statistics

    out: AllowedStatisticList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.allowed_statistics._deserialize_json(item))
    return out
