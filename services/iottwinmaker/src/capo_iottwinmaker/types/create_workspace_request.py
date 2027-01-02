"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CreateWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.role_arn
    import capo_iottwinmaker.types.s3_location
    import capo_iottwinmaker.types.tag_map


class CreateWorkspaceRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the workspace.</p>"""
    s3_location: NotRequired["capo_iottwinmaker.types.s3_location.S3Location"]
    """<p>The ARN of the S3 bucket where resources associated with the workspace are stored.</p>"""
    role: NotRequired["capo_iottwinmaker.types.role_arn.RoleArn"]
    """<p>The ARN of the execution role associated with the workspace.</p>"""
    tags: NotRequired["capo_iottwinmaker.types.tag_map.TagMap"]
    """<p>Metadata that you can use to manage the workspace</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWorkspaceRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "s3_location" in value:
        out["s3Location"] = value["s3_location"]
    if "role" in value:
        out["role"] = value["role"]
    if "tags" in value:
        import capo_iottwinmaker.types.tag_map

        out["tags"] = capo_iottwinmaker.types.tag_map._serialize_json(value["tags"])
    return out
