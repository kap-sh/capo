"""Generated from Smithy shape ``com.amazonaws.devopsagent#DeleteAssetFileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.asset_file_path
    import capo_devops_agent.types.resource_id


class DeleteAssetFileRequest(TypedDict, closed=True):
    agent_space_id: (
        "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier"
    )
    """<p>The unique identifier for the agent space containing the asset</p>"""
    asset_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier of the asset containing the file</p>"""
    path: "capo_devops_agent.types.asset_file_path.AssetFilePath"
    """<p>The path of the file within the asset to delete</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAssetFileRequest) -> dict:
    out: dict = {}
    return out
