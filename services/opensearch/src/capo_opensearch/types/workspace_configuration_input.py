"""Generated from Smithy shape ``com.amazonaws.opensearch#WorkspaceConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.string


class WorkspaceConfigurationInput(TypedDict, closed=True):
    name: "capo_opensearch.types.string.String"
    """<p>The name of the workspace to create. Must be between 1 and 40 characters and can contain alphanumeric characters, parentheses, brackets, hyphens, underscores, and spaces.</p>"""
    workspace_type: "capo_opensearch.types.string.String"
    """<p>The type of workspace to create, which determines the use-case features enabled for the workspace. Valid values are <code>OBSERVABILITY</code>, <code>SECURITY_ANALYTICS</code>, and <code>SEARCH</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceConfigurationInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["workspaceType"] = value["workspace_type"]
    return out
