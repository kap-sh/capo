"""Generated from Smithy shape ``com.amazonaws.lakeformation#ContextAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.context_attribute

ContextAttributesList: TypeAlias = list[
    "capo_lakeformation.types.context_attribute.ContextAttribute"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContextAttributesList) -> list:
    import capo_lakeformation.types.context_attribute

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.context_attribute.serialize_json(item))
    return out


def deserialize_json(data: list) -> ContextAttributesList:
    import capo_lakeformation.types.context_attribute

    out: ContextAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.context_attribute.deserialize_json(item))
    return out
