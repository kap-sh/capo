"""Generated from Smithy shape ``com.amazonaws.devopsagent#CreateAssetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.asset_content
    import capo_devops_agent.types.asset_type


class CreateAssetRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space where the asset will be created</p>"""
    asset_type: "capo_devops_agent.types.asset_type.AssetType"
    """<p>The type of asset to create</p>"""
    metadata: NotRequired["object"]
    """<p>The metadata describing this asset</p>"""
    content: "capo_devops_agent.types.asset_content.AssetContent"
    """<p>The content for the asset. Provide a single file, a zip bundle, or a sourceUrl to import from an external source.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier used for idempotent asset creation</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssetRequest) -> dict:
    out: dict = {}
    out["assetType"] = value["asset_type"]
    if "metadata" in value:
        out["metadata"] = value["metadata"]
    import capo_devops_agent.types.asset_content

    out["content"] = capo_devops_agent.types.asset_content._serialize_json(
        value["content"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
