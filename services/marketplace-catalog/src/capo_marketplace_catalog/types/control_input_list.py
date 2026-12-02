"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ControlInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.control_input

ControlInputList: TypeAlias = list[
    "capo_marketplace_catalog.types.control_input.ControlInput"
]


# --- restJson1 ser/de ---
def serialize_json(value: ControlInputList) -> list:
    import capo_marketplace_catalog.types.control_input

    out: list = []
    for item in value:
        out.append(capo_marketplace_catalog.types.control_input.serialize_json(item))
    return out


def deserialize_json(data: list) -> ControlInputList:
    import capo_marketplace_catalog.types.control_input

    out: ControlInputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_catalog.types.control_input.deserialize_json(item))
    return out
