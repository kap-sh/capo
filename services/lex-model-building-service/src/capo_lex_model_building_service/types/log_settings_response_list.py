"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#LogSettingsResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.log_settings_response

LogSettingsResponseList: TypeAlias = list[
    "capo_lex_model_building_service.types.log_settings_response.LogSettingsResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogSettingsResponseList:
    import capo_lex_model_building_service.types.log_settings_response

    out: LogSettingsResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_model_building_service.types.log_settings_response._deserialize_json(
                item
            )
        )
    return out
