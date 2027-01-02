"""Generated from Smithy shape ``com.amazonaws.amp#WorkspaceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_amp.types.kms_key_arn
    import capo_amp.types.tag_map
    import capo_amp.types.workspace_alias
    import capo_amp.types.workspace_arn
    import capo_amp.types.workspace_id
    import capo_amp.types.workspace_status


class WorkspaceSummary(TypedDict, closed=True):
    workspace_id: "capo_amp.types.workspace_id.WorkspaceId"
    """<p>The unique ID for the workspace.</p>"""
    alias: NotRequired["capo_amp.types.workspace_alias.WorkspaceAlias"]
    """<p>The alias that is assigned to this workspace to help identify it. It does not need to be unique.</p>"""
    arn: "capo_amp.types.workspace_arn.WorkspaceArn"
    """<p>The ARN of the workspace.</p>"""
    status: "capo_amp.types.workspace_status.WorkspaceStatus"
    """<p>The current status of the workspace.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time that the workspace was created.</p>"""
    tags: NotRequired["capo_amp.types.tag_map.TagMap"]
    """<p>The list of tag keys and values that are associated with the workspace.</p>"""
    kms_key_arn: NotRequired["capo_amp.types.kms_key_arn.KmsKeyArn"]
    """<p>(optional) If the workspace was created with a customer managed KMS key, the ARN for the key used.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkspaceSummary:
    out: WorkspaceSummary = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("alias") is not None:
        out["alias"] = data["alias"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("status") is not None:
        import capo_amp.types.workspace_status

        out["status"] = capo_amp.types.workspace_status._deserialize_json(
            data["status"]
        )
    else:
        raise DeserializationError("WorkspaceSummary.status required")
    if data.get("createdAt") is not None:
        import capo_amp.types._prelude.timestamp

        out["created_at"] = capo_amp.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_amp.types.tag_map

        out["tags"] = capo_amp.types.tag_map._deserialize_json(data["tags"])
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
