"""Generated from Smithy shape ``com.amazonaws.connect#ImportWorkspaceMediaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.media_source
    import capo_connect.types.media_type
    import capo_connect.types.workspace_id


class ImportWorkspaceMediaRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Amazon Connect instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    workspace_id: "capo_connect.types.workspace_id.WorkspaceId"
    """<p>The identifier of the workspace.</p>"""
    media_type: "capo_connect.types.media_type.MediaType"
    """<p>The type of media. Valid values are: <code>IMAGE_LOGO_FAVICON</code> and <code>IMAGE_LOGO_HORIZONTAL</code>.</p>"""
    media_source: "capo_connect.types.media_source.MediaSource"
    """<p>The media source. Can be an S3 presigned URL or a base64-encoded string.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ImportWorkspaceMediaRequest) -> dict:
    out: dict = {}
    import capo_connect.types.media_type

    out["MediaType"] = capo_connect.types.media_type.serialize_json(value["media_type"])
    out["MediaSource"] = value["media_source"]
    return out


def deserialize_json(data: dict) -> ImportWorkspaceMediaRequest:
    out: ImportWorkspaceMediaRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("MediaType") is not None:
        import capo_connect.types.media_type

        out["media_type"] = capo_connect.types.media_type.deserialize_json(
            data["MediaType"]
        )
    else:
        import typing

        out["media_type"] = typing.cast("capo_connect.types.media_type.MediaType", "")
    if data.get("MediaSource") is not None:
        out["media_source"] = data["MediaSource"]
    else:
        out["media_source"] = ""
    return out
