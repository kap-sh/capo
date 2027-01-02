"""Generated from Smithy shape ``com.amazonaws.controlcatalog#MappingTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.mapping_type

MappingTypeFilterList: TypeAlias = list[
    "capo_controlcatalog.types.mapping_type.MappingType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MappingTypeFilterList) -> list:
    import capo_controlcatalog.types.mapping_type

    out: list = []
    for item in value:
        out.append(capo_controlcatalog.types.mapping_type._serialize_json(item))
    return out
