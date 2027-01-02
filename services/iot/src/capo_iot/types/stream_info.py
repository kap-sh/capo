"""Generated from Smithy shape ``com.amazonaws.iot#StreamInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type
    import capo_iot.types.role_arn
    import capo_iot.types.stream_arn
    import capo_iot.types.stream_description
    import capo_iot.types.stream_files
    import capo_iot.types.stream_id
    import capo_iot.types.stream_version


class StreamInfo(TypedDict, closed=True):
    stream_id: NotRequired["capo_iot.types.stream_id.StreamId"]
    """<p>The stream ID.</p>"""
    stream_arn: NotRequired["capo_iot.types.stream_arn.StreamArn"]
    """<p>The stream ARN.</p>"""
    stream_version: NotRequired["capo_iot.types.stream_version.StreamVersion"]
    """<p>The stream version.</p>"""
    description: NotRequired["capo_iot.types.stream_description.StreamDescription"]
    """<p>The description of the stream.</p>"""
    files: NotRequired["capo_iot.types.stream_files.StreamFiles"]
    """<p>The files to stream.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date when the stream was created.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date when the stream was last updated.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>An IAM role IoT assumes to access your S3 files.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StreamInfo:
    out: StreamInfo = {}  # type: ignore[typeddict-item]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("streamArn") is not None:
        out["stream_arn"] = data["streamArn"]
    if data.get("streamVersion") is not None:
        out["stream_version"] = data["streamVersion"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("files") is not None:
        import capo_iot.types.stream_files

        out["files"] = capo_iot.types.stream_files._deserialize_json(data["files"])
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    return out
