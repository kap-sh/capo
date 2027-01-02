"""Generated from Smithy shape ``com.amazonaws.iot#Fields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.field

Fields: TypeAlias = list["capo_iot.types.field.Field"]


# --- restJson1 ser/de ---
def _serialize_json(value: Fields) -> list:
    import capo_iot.types.field

    out: list = []
    for item in value:
        out.append(capo_iot.types.field._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Fields:
    import capo_iot.types.field

    out: Fields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.field._deserialize_json(item))
    return out
