"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StartDataCollectionByAgentIdsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.agent_configuration_status_list


class StartDataCollectionByAgentIdsResponse(TypedDict, closed=True):
    agents_configuration_status: NotRequired[
        "capo_application_discovery_service.types.agent_configuration_status_list.AgentConfigurationStatusList"
    ]
    """<p>Information about agents that were instructed to start collecting data. Information includes the agent ID, a description of the operation performed, and whether the agent configuration was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartDataCollectionByAgentIdsResponse:
    out: StartDataCollectionByAgentIdsResponse = {}  # type: ignore[typeddict-item]
    if data.get("agentsConfigurationStatus") is not None:
        import capo_application_discovery_service.types.agent_configuration_status_list

        out["agents_configuration_status"] = (
            capo_application_discovery_service.types.agent_configuration_status_list._deserialize_aws_json_1_1(
                data["agentsConfigurationStatus"]
            )
        )
    return out
