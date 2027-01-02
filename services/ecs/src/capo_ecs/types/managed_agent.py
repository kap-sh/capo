"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedAgent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.managed_agent_name
    import capo_ecs.types.string
    import capo_ecs.types.timestamp


class ManagedAgent(TypedDict, closed=True):
    last_started_at: NotRequired["capo_ecs.types.timestamp.Timestamp"]
    """<p>The Unix timestamp for the time when the managed agent was last started.</p>"""
    name: NotRequired["capo_ecs.types.managed_agent_name.ManagedAgentName"]
    """<p>The name of the managed agent. When the execute command feature is turned on, the managed agent name is <code>ExecuteCommandAgent</code>.</p>"""
    reason: NotRequired["capo_ecs.types.string.String"]
    """<p>The reason for why the managed agent is in the state it is in.</p>"""
    last_status: NotRequired["capo_ecs.types.string.String"]
    """<p>The last known status of the managed agent.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ManagedAgent:
    out: ManagedAgent = {}  # type: ignore[typeddict-item]
    if data.get("lastStartedAt") is not None:
        import capo_ecs.types.timestamp

        out["last_started_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["lastStartedAt"]
        )
    if data.get("name") is not None:
        import capo_ecs.types.managed_agent_name

        out["name"] = capo_ecs.types.managed_agent_name._deserialize_aws_json_1_1(
            data["name"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("lastStatus") is not None:
        out["last_status"] = data["lastStatus"]
    return out
