"""Generated from Smithy shape ``com.amazonaws.connect#PrimaryValuesSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.primary_value

PrimaryValuesSet: TypeAlias = list["capo_connect.types.primary_value.PrimaryValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: PrimaryValuesSet) -> list:
    import capo_connect.types.primary_value

    out: list = []
    for item in value:
        out.append(capo_connect.types.primary_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PrimaryValuesSet:
    import capo_connect.types.primary_value

    out: PrimaryValuesSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.primary_value._deserialize_json(item))
    return out
