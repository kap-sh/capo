"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#UpdateWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.role_arn
    import capo_iottwinmaker.types.s3_location


class UpdateWorkspaceRequest(TypedDict, closed=True):
    workspace_id: "capo_iottwinmaker.types.id.Id"
    """<p>The ID of the workspace.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The description of the workspace.</p>"""
    role: NotRequired["capo_iottwinmaker.types.role_arn.RoleArn"]
    """<p>The ARN of the execution role associated with the workspace.</p>"""
    s3_location: NotRequired["capo_iottwinmaker.types.s3_location.S3Location"]
    """<p>The ARN of the S3 bucket where resources associated with the workspace are stored.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateWorkspaceRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "role" in value:
        out["role"] = value["role"]
    if "s3_location" in value:
        out["s3Location"] = value["s3_location"]
    return out


def deserialize_json(data: dict) -> UpdateWorkspaceRequest:
    out: UpdateWorkspaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("role") is not None:
        out["role"] = data["role"]
    if data.get("s3Location") is not None:
        out["s3_location"] = data["s3Location"]
    return out
