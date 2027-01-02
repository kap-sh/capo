"""Generated from Smithy shape ``com.amazonaws.datasync#AgentListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.agent_arn
    import capo_datasync.types.agent_status
    import capo_datasync.types.platform
    import capo_datasync.types.tag_value


class AgentListEntry(TypedDict, closed=True):
    agent_arn: NotRequired["capo_datasync.types.agent_arn.AgentArn"]
    """<p>The Amazon Resource Name (ARN) of a DataSync agent.</p>"""
    name: NotRequired["capo_datasync.types.tag_value.TagValue"]
    """<p>The name of an agent.</p>"""
    status: NotRequired["capo_datasync.types.agent_status.AgentStatus"]
    """<p>The status of an agent.</p> <ul> <li> <p>If the status is <code>ONLINE</code>, the agent is configured properly and ready to use.</p> </li> <li> <p>If the status is <code>OFFLINE</code>, the agent has been out of contact with DataSync for five minutes or longer. This can happen for a few reasons. For more information, see <a href="https://docs.aws.amazon.com/datasync/latest/userguide/troubleshooting-datasync-agents.html#troubleshoot-agent-offline">What do I do if my agent is offline?</a> </p> </li> </ul>"""
    platform: NotRequired["capo_datasync.types.platform.Platform"]
    """<p>The platform-related details about the agent, such as the version number.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgentListEntry:
    out: AgentListEntry = {}  # type: ignore[typeddict-item]
    if data.get("AgentArn") is not None:
        out["agent_arn"] = data["AgentArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_datasync.types.agent_status

        out["status"] = capo_datasync.types.agent_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Platform") is not None:
        import capo_datasync.types.platform

        out["platform"] = capo_datasync.types.platform._deserialize_aws_json_1_1(
            data["Platform"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AgentListEntry:
    out: AgentListEntry = {}  # type: ignore[typeddict-item]
    if data.get("AgentArn") is not None:
        out["agent_arn"] = data["AgentArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_datasync.types.agent_status

        out["status"] = capo_datasync.types.agent_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("Platform") is not None:
        import capo_datasync.types.platform

        out["platform"] = capo_datasync.types.platform._deserialize_cbor(
            data["Platform"]
        )
    return out
