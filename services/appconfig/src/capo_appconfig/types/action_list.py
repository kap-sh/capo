"""Generated from Smithy shape ``com.amazonaws.appconfig#ActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.action

ActionList: TypeAlias = list["capo_appconfig.types.action.Action"]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionList) -> list:
    import capo_appconfig.types.action

    out: list = []
    for item in value:
        out.append(capo_appconfig.types.action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ActionList:
    import capo_appconfig.types.action

    out: ActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.action._deserialize_json(item))
    return out
