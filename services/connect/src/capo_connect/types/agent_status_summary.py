"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_status_id
    import capo_connect.types.agent_status_name
    import capo_connect.types.agent_status_type
    import capo_connect.types.arn
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class AgentStatusSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.agent_status_id.AgentStatusId"]
    """<p>The identifier for an agent status.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the agent status.</p>"""
    name: NotRequired["capo_connect.types.agent_status_name.AgentStatusName"]
    """<p>The name of the agent status.</p>"""
    type: NotRequired["capo_connect.types.agent_status_type.AgentStatusType"]
    """<p>The type of the agent status.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgentStatusSummary:
    out: AgentStatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_connect.types.agent_status_type

        out["type"] = capo_connect.types.agent_status_type._deserialize_json(
            data["Type"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
