"""Generated from Smithy shape ``com.amazonaws.appflow#OAuth2GrantTypeSupportedList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.o_auth2_grant_type

OAuth2GrantTypeSupportedList: TypeAlias = list[
    "capo_appflow.types.o_auth2_grant_type.OAuth2GrantType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OAuth2GrantTypeSupportedList:
    import capo_appflow.types.o_auth2_grant_type

    out: OAuth2GrantTypeSupportedList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.o_auth2_grant_type._deserialize_json(item))
    return out
