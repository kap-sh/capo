"""Generated from Smithy shape ``com.amazonaws.sustainability#EmissionsTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.emissions_type

EmissionsTypeList: TypeAlias = list[
    "capo_sustainability.types.emissions_type.EmissionsType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmissionsTypeList) -> list:
    import capo_sustainability.types.emissions_type

    out: list = []
    for item in value:
        out.append(capo_sustainability.types.emissions_type._serialize_json(item))
    return out
