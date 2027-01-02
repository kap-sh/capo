"""Generated from Smithy shape ``com.amazonaws.apigateway#MapOfMethodSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.method_setting
    import capo_api_gateway.types.string

MapOfMethodSettings: TypeAlias = dict[
    "capo_api_gateway.types.string.String",
    "capo_api_gateway.types.method_setting.MethodSetting",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfMethodSettings:
    out: MapOfMethodSettings = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_api_gateway.types.method_setting

        out[key] = capo_api_gateway.types.method_setting._deserialize_json(value)
    return out
