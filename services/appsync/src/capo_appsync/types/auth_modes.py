"""Generated from Smithy shape ``com.amazonaws.appsync#AuthModes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.auth_mode

AuthModes: TypeAlias = list["capo_appsync.types.auth_mode.AuthMode"]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthModes) -> list:
    import capo_appsync.types.auth_mode

    out: list = []
    for item in value:
        out.append(capo_appsync.types.auth_mode._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AuthModes:
    import capo_appsync.types.auth_mode

    out: AuthModes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.auth_mode._deserialize_json(item))
    return out
