"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedAgentStateChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.managed_agent_name
    import capo_ecs.types.string


class ManagedAgentStateChange(TypedDict, closed=True):
    container_name: "capo_ecs.types.string.String"
    """<p>The name of the container that's associated with the managed agent.</p>"""
    managed_agent_name: "capo_ecs.types.managed_agent_name.ManagedAgentName"
    """<p>The name of the managed agent.</p>"""
    status: "capo_ecs.types.string.String"
    """<p>The status of the managed agent.</p>"""
    reason: NotRequired["capo_ecs.types.string.String"]
    """<p>The reason for the status of the managed agent.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedAgentStateChange) -> dict:
    out: dict = {}
    out["containerName"] = value["container_name"]
    import capo_ecs.types.managed_agent_name

    out["managedAgentName"] = capo_ecs.types.managed_agent_name._serialize_aws_json_1_1(
        value["managed_agent_name"]
    )
    out["status"] = value["status"]
    if "reason" in value:
        out["reason"] = value["reason"]
    return out
