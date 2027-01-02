"""Generated from Smithy shape ``com.amazonaws.appflow#DestinationFlowConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.destination_flow_config

DestinationFlowConfigList: TypeAlias = list[
    "capo_appflow.types.destination_flow_config.DestinationFlowConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationFlowConfigList) -> list:
    import capo_appflow.types.destination_flow_config

    out: list = []
    for item in value:
        out.append(capo_appflow.types.destination_flow_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DestinationFlowConfigList:
    import capo_appflow.types.destination_flow_config

    out: DestinationFlowConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.destination_flow_config._deserialize_json(item))
    return out
