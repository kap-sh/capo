"""Generated from Smithy shape ``com.amazonaws.appflow#AuthParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.auth_parameter

AuthParameterList: TypeAlias = list["capo_appflow.types.auth_parameter.AuthParameter"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthParameterList:
    import capo_appflow.types.auth_parameter

    out: AuthParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.auth_parameter._deserialize_json(item))
    return out
