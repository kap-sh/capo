"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#StreamInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.data_retention_in_hours
    import capo_kinesis_video.types.device_name
    import capo_kinesis_video.types.kms_key_id
    import capo_kinesis_video.types.media_type
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.status
    import capo_kinesis_video.types.stream_name
    import capo_kinesis_video.types.timestamp
    import capo_kinesis_video.types.version


class StreamInfo(TypedDict, closed=True):
    device_name: NotRequired["capo_kinesis_video.types.device_name.DeviceName"]
    """<p>The name of the device that is associated with the stream.</p>"""
    stream_name: NotRequired["capo_kinesis_video.types.stream_name.StreamName"]
    """<p>The name of the stream.</p>"""
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the stream.</p>"""
    media_type: NotRequired["capo_kinesis_video.types.media_type.MediaType"]
    """<p>The <code>MediaType</code> of the stream. </p>"""
    kms_key_id: NotRequired["capo_kinesis_video.types.kms_key_id.KmsKeyId"]
    """<p>The ID of the Key Management Service (KMS) key that Kinesis Video Streams uses to encrypt data on the stream.</p>"""
    version: NotRequired["capo_kinesis_video.types.version.Version"]
    """<p>The version of the stream.</p>"""
    status: NotRequired["capo_kinesis_video.types.status.Status"]
    """<p>The status of the stream.</p>"""
    creation_time: NotRequired["capo_kinesis_video.types.timestamp.Timestamp"]
    """<p>A time stamp that indicates when the stream was created.</p>"""
    data_retention_in_hours: NotRequired[
        "capo_kinesis_video.types.data_retention_in_hours.DataRetentionInHours"
    ]
    """<p>How long the stream retains data, in hours.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StreamInfo:
    out: StreamInfo = {}  # type: ignore[typeddict-item]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("StreamName") is not None:
        out["stream_name"] = data["StreamName"]
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    if data.get("MediaType") is not None:
        out["media_type"] = data["MediaType"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Status") is not None:
        import capo_kinesis_video.types.status

        out["status"] = capo_kinesis_video.types.status._deserialize_json(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_kinesis_video.types.timestamp

        out["creation_time"] = capo_kinesis_video.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("DataRetentionInHours") is not None:
        out["data_retention_in_hours"] = data["DataRetentionInHours"]
    return out
