"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetFileContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_file_body
    import capo_devops_agent.types.asset_file_path


class AssetFileContent(TypedDict, closed=True):
    path: "capo_devops_agent.types.asset_file_path.AssetFilePath"
    """<p>The path of the file within the asset</p>"""
    body: "capo_devops_agent.types.asset_file_body.AssetFileBody"
    """<p>The file content</p>"""
    metadata: NotRequired["object"]
    """<p>Optional metadata for this file</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetFileContent) -> dict:
    out: dict = {}
    out["path"] = value["path"]
    import capo_devops_agent.types.asset_file_body

    out["body"] = capo_devops_agent.types.asset_file_body._serialize_json(value["body"])
    if "metadata" in value:
        out["metadata"] = value["metadata"]
    return out
