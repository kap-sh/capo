"""Generated from Smithy shape ``com.amazonaws.sustainability#EmissionsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.emissions
    import capo_sustainability.types.emissions_type

EmissionsMap: TypeAlias = dict[
    "capo_sustainability.types.emissions_type.EmissionsType",
    "capo_sustainability.types.emissions.Emissions",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmissionsMap:
    out: EmissionsMap = {}
    for key, value in data.items():
        import capo_sustainability.types.emissions_type

        if value is None:
            continue
        import capo_sustainability.types.emissions

        out[capo_sustainability.types.emissions_type._deserialize_json(key)] = (
            capo_sustainability.types.emissions._deserialize_json(value)
        )
    return out
