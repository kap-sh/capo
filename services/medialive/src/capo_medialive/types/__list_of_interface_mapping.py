"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInterfaceMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.interface_mapping

__listOfInterfaceMapping: TypeAlias = list[
    "capo_medialive.types.interface_mapping.InterfaceMapping"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInterfaceMapping:
    import capo_medialive.types.interface_mapping

    out: __listOfInterfaceMapping = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.interface_mapping._deserialize_json(item))
    return out
