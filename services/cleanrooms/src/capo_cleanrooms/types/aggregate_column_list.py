"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AggregateColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.aggregate_column

AggregateColumnList: TypeAlias = list[
    "capo_cleanrooms.types.aggregate_column.AggregateColumn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregateColumnList) -> list:
    import capo_cleanrooms.types.aggregate_column

    out: list = []
    for item in value:
        out.append(capo_cleanrooms.types.aggregate_column._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AggregateColumnList:
    import capo_cleanrooms.types.aggregate_column

    out: AggregateColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.aggregate_column._deserialize_json(item))
    return out
