"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AggregateTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.aggregate_type

AggregateTypes: TypeAlias = list["capo_iotsitewise.types.aggregate_type.AggregateType"]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregateTypes) -> list:
    import capo_iotsitewise.types.aggregate_type

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.aggregate_type._serialize_json(item))
    return out
