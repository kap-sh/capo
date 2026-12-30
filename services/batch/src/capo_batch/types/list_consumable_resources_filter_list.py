"""Generated from Smithy shape ``com.amazonaws.batch#ListConsumableResourcesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.key_values_pair

ListConsumableResourcesFilterList: TypeAlias = list[
    "capo_batch.types.key_values_pair.KeyValuesPair"
]


# --- restJson1 ser/de ---
def serialize_json(value: ListConsumableResourcesFilterList) -> list:
    import capo_batch.types.key_values_pair

    out: list = []
    for item in value:
        out.append(capo_batch.types.key_values_pair.serialize_json(item))
    return out
