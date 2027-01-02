"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#AgentNetworkInfoList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.agent_network_info

AgentNetworkInfoList: TypeAlias = list[
    "capo_application_discovery_service.types.agent_network_info.AgentNetworkInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentNetworkInfoList:
    import capo_application_discovery_service.types.agent_network_info

    out: AgentNetworkInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.agent_network_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: AgentNetworkInfoList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
