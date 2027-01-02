"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#BatchDeleteAgentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.delete_agents


class BatchDeleteAgentsRequest(TypedDict, closed=True):
    delete_agents: "capo_application_discovery_service.types.delete_agents.DeleteAgents"
    """<p> The list of agents to delete. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDeleteAgentsRequest) -> dict:
    out: dict = {}
    import capo_application_discovery_service.types.delete_agents

    out["deleteAgents"] = (
        capo_application_discovery_service.types.delete_agents._serialize_aws_json_1_1(
            value["delete_agents"]
        )
    )
    return out
