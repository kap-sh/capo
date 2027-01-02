"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#AgentConfigurationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.agent_configuration_status

AgentConfigurationStatusList: TypeAlias = list[
    "capo_application_discovery_service.types.agent_configuration_status.AgentConfigurationStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentConfigurationStatusList:
    import capo_application_discovery_service.types.agent_configuration_status

    out: AgentConfigurationStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.agent_configuration_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
