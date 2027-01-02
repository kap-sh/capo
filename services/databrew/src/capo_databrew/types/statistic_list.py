"""Generated from Smithy shape ``com.amazonaws.databrew#StatisticList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.statistic

StatisticList: TypeAlias = list["capo_databrew.types.statistic.Statistic"]


# --- restJson1 ser/de ---
def _serialize_json(value: StatisticList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StatisticList:
    return [item for item in data if item is not None]
