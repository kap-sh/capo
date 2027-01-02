"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ListEdgeAgentConfigurationsEdgeConfigList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.list_edge_agent_configurations_edge_config

ListEdgeAgentConfigurationsEdgeConfigList: TypeAlias = list[
    "capo_kinesis_video.types.list_edge_agent_configurations_edge_config.ListEdgeAgentConfigurationsEdgeConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListEdgeAgentConfigurationsEdgeConfigList:
    import capo_kinesis_video.types.list_edge_agent_configurations_edge_config

    out: ListEdgeAgentConfigurationsEdgeConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video.types.list_edge_agent_configurations_edge_config._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ListEdgeAgentConfigurationsEdgeConfigList) -> list[Any]:
    import capo_kinesis_video.types.list_edge_agent_configurations_edge_config

    return [
        capo_kinesis_video.types.list_edge_agent_configurations_edge_config._redact_sensitive(
            item
        )
        for item in value
    ]
