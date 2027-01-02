"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#AgentConfigurationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.boolean
    import capo_application_discovery_service.types.string


class AgentConfigurationStatus(TypedDict, closed=True):
    agent_id: NotRequired["capo_application_discovery_service.types.string.String"]
    """<p>The agent ID.</p>"""
    operation_succeeded: "capo_application_discovery_service.types.boolean.Boolean"
    """<p>Information about the status of the <code>StartDataCollection</code> and <code>StopDataCollection</code> operations. The system has recorded the data collection operation. The agent receives this command the next time it polls for a new command. </p>"""
    description: NotRequired["capo_application_discovery_service.types.string.String"]
    """<p>A description of the operation performed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgentConfigurationStatus:
    out: AgentConfigurationStatus = {}  # type: ignore[typeddict-item]
    if data.get("agentId") is not None:
        out["agent_id"] = data["agentId"]
    if data.get("operationSucceeded") is not None:
        out["operation_succeeded"] = data["operationSucceeded"]
    else:
        out["operation_succeeded"] = False
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
