"""Generated from Smithy shape ``com.amazonaws.ssmincidents#ActionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.action

ActionsList: TypeAlias = list["capo_ssm_incidents.types.action.Action"]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionsList) -> list:
    import capo_ssm_incidents.types.action

    out: list = []
    for item in value:
        out.append(capo_ssm_incidents.types.action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ActionsList:
    import capo_ssm_incidents.types.action

    out: ActionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_incidents.types.action._deserialize_json(item))
    return out
