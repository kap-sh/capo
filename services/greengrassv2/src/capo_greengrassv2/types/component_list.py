"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.component

ComponentList: TypeAlias = list["capo_greengrassv2.types.component.Component"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentList:
    import capo_greengrassv2.types.component

    out: ComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrassv2.types.component._deserialize_json(item))
    return out
