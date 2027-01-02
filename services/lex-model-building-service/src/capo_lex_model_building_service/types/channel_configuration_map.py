"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#ChannelConfigurationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.string

ChannelConfigurationMap: TypeAlias = dict[
    "capo_lex_model_building_service.types.string.String",
    "capo_lex_model_building_service.types.string.String",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelConfigurationMap:
    out: ChannelConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
