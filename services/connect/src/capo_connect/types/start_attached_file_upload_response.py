"""Generated from Smithy shape ``com.amazonaws.connect#StartAttachedFileUploadResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.created_by_info
    import capo_connect.types.file_id
    import capo_connect.types.file_status_type
    import capo_connect.types.iso8601_datetime
    import capo_connect.types.upload_url_metadata


class StartAttachedFileUploadResponse(TypedDict, closed=True):
    file_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The unique identifier of the attached file resource (ARN).</p>"""
    file_id: NotRequired["capo_connect.types.file_id.FileId"]
    """<p>The unique identifier of the attached file resource.</p>"""
    creation_time: NotRequired["capo_connect.types.iso8601_datetime.ISO8601Datetime"]
    """<p>The time of Creation of the file resource as an ISO timestamp. It's specified in ISO 8601 format: <code>yyyy-MM-ddThh:mm:ss.SSSZ</code>. For example, <code>2024-05-03T02:41:28.172Z</code>.</p>"""
    file_status: NotRequired["capo_connect.types.file_status_type.FileStatusType"]
    """<p>The current status of the attached file.</p>"""
    created_by: NotRequired["capo_connect.types.created_by_info.CreatedByInfo"]
    """<p>Represents the identity that created the file.</p>"""
    upload_url_metadata: NotRequired[
        "capo_connect.types.upload_url_metadata.UploadUrlMetadata"
    ]
    """<p>The headers to be provided while uploading the file to the URL.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartAttachedFileUploadResponse:
    out: StartAttachedFileUploadResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileArn") is not None:
        out["file_arn"] = data["FileArn"]
    if data.get("FileId") is not None:
        out["file_id"] = data["FileId"]
    if data.get("CreationTime") is not None:
        out["creation_time"] = data["CreationTime"]
    if data.get("FileStatus") is not None:
        import capo_connect.types.file_status_type

        out["file_status"] = capo_connect.types.file_status_type._deserialize_json(
            data["FileStatus"]
        )
    if data.get("CreatedBy") is not None:
        import capo_connect.types.created_by_info

        out["created_by"] = capo_connect.types.created_by_info._deserialize_json(
            data["CreatedBy"]
        )
    if data.get("UploadUrlMetadata") is not None:
        import capo_connect.types.upload_url_metadata

        out["upload_url_metadata"] = (
            capo_connect.types.upload_url_metadata._deserialize_json(
                data["UploadUrlMetadata"]
            )
        )
    return out
