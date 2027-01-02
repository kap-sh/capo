"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceSearchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp
    import capo_connect.types.visibility
    import capo_connect.types.workspace_description
    import capo_connect.types.workspace_id
    import capo_connect.types.workspace_name
    import capo_connect.types.workspace_title


class WorkspaceSearchSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.workspace_id.WorkspaceId"]
    """<p>The unique identifier of the workspace.</p>"""
    name: NotRequired["capo_connect.types.workspace_name.WorkspaceName"]
    """<p>The name of the workspace.</p>"""
    visibility: NotRequired["capo_connect.types.visibility.Visibility"]
    """<p>The visibility setting of the workspace. Valid values are: <code>ALL</code> (all users), <code>ASSIGNED</code> (only assigned users and routing profiles), <code>PUBLIC</code> (end customers who sign in with a customer profile), and <code>NONE</code> (not visible).</p>"""
    description: NotRequired[
        "capo_connect.types.workspace_description.WorkspaceDescription"
    ]
    """<p>The description of the workspace.</p>"""
    title: NotRequired["capo_connect.types.workspace_title.WorkspaceTitle"]
    """<p>The title displayed for the workspace.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the workspace.</p>"""
    created_at: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the workspace was created.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags associated with the workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkspaceSearchSummary:
    out: WorkspaceSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Visibility") is not None:
        import capo_connect.types.visibility

        out["visibility"] = capo_connect.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreatedAt") is not None:
        import capo_connect.types.timestamp

        out["created_at"] = capo_connect.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    return out
