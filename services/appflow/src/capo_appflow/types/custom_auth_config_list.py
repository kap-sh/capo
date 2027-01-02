"""Generated from Smithy shape ``com.amazonaws.appflow#CustomAuthConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.custom_auth_config

CustomAuthConfigList: TypeAlias = list[
    "capo_appflow.types.custom_auth_config.CustomAuthConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomAuthConfigList:
    import capo_appflow.types.custom_auth_config

    out: CustomAuthConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.custom_auth_config._deserialize_json(item))
    return out
