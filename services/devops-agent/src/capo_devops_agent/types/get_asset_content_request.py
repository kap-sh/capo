"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAssetContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.resource_id


class GetAssetContentRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space containing the asset</p>"""
    asset_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier of the asset</p>"""
    asset_version: NotRequired["int"]
    """<p>The specific asset version to export. If omitted, the latest version is returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAssetContentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAssetContentRequest:
    out: GetAssetContentRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("assetId") is not None:
        out["asset_id"] = data["assetId"]
    else:
        out["asset_id"] = ""
    if data.get("assetVersion") is not None:
        out["asset_version"] = data["assetVersion"]
    return out
