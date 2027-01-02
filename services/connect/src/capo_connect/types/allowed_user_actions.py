"""Generated from Smithy shape ``com.amazonaws.connect#AllowedUserActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.allowed_user_action

AllowedUserActions: TypeAlias = list[
    "capo_connect.types.allowed_user_action.AllowedUserAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedUserActions) -> list:
    import capo_connect.types.allowed_user_action

    out: list = []
    for item in value:
        out.append(capo_connect.types.allowed_user_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AllowedUserActions:
    import capo_connect.types.allowed_user_action

    out: AllowedUserActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.allowed_user_action._deserialize_json(item))
    return out
