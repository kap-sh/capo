"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateAssetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.asset_content
    import capo_devops_agent.types.resource_id


class UpdateAssetRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space containing the asset</p>"""
    asset_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier of the asset to update</p>"""
    metadata: NotRequired["object"]
    """<p>Metadata fields to update. Only the fields present in this document are updated. Omitted fields retain their current values.</p>"""
    content: NotRequired["capo_devops_agent.types.asset_content.AssetContent"]
    """<p>Optional content update. A single file adds or replaces one file; a zip replaces all files; a sourceUrl re-syncs from the original source.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier used for idempotent asset update</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAssetRequest) -> dict:
    out: dict = {}
    if "metadata" in value:
        out["metadata"] = value["metadata"]
    if "content" in value:
        import capo_devops_agent.types.asset_content

        out["content"] = capo_devops_agent.types.asset_content.serialize_json(
            value["content"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> UpdateAssetRequest:
    out: UpdateAssetRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceId") is not None:
        out["agent_space_id"] = data["agentSpaceId"]
    else:
        out["agent_space_id"] = ""
    if data.get("assetId") is not None:
        out["asset_id"] = data["assetId"]
    else:
        out["asset_id"] = ""
    if data.get("metadata") is not None:
        out["metadata"] = data["metadata"]
    if data.get("content") is not None:
        import capo_devops_agent.types.asset_content

        out["content"] = capo_devops_agent.types.asset_content.deserialize_json(
            data["content"]
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
