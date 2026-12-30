"""Generated from Smithy shape ``com.amazonaws.appflow#OAuth2CustomPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.o_auth2_custom_parameter

OAuth2CustomPropertiesList: TypeAlias = list[
    "capo_appflow.types.o_auth2_custom_parameter.OAuth2CustomParameter"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> OAuth2CustomPropertiesList:
    import capo_appflow.types.o_auth2_custom_parameter

    out: OAuth2CustomPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.o_auth2_custom_parameter.deserialize_json(item))
    return out
