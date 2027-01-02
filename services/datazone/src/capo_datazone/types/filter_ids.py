"""Generated from Smithy shape ``com.amazonaws.datazone#FilterIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.filter_id

FilterIds: TypeAlias = list["capo_datazone.types.filter_id.FilterId"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> FilterIds:
    return [item for item in data if item is not None]
