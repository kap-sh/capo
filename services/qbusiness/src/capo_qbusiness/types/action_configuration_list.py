"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.action_configuration

ActionConfigurationList: TypeAlias = list[
    "capo_qbusiness.types.action_configuration.ActionConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ActionConfigurationList) -> list:
    import capo_qbusiness.types.action_configuration

    out: list = []
    for item in value:
        out.append(capo_qbusiness.types.action_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ActionConfigurationList:
    import capo_qbusiness.types.action_configuration

    out: ActionConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.action_configuration._deserialize_json(item))
    return out
