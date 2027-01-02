"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#DescribeStreamStorageConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.stream_name
    import capo_kinesis_video.types.stream_storage_configuration


class DescribeStreamStorageConfigurationOutput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis_video.types.stream_name.StreamName"]
    """<p>The name of the stream.</p>"""
    stream_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the stream.</p>"""
    stream_storage_configuration: NotRequired[
        "capo_kinesis_video.types.stream_storage_configuration.StreamStorageConfiguration"
    ]
    """<p>The current storage configuration for the stream, including the default storage tier and other storage-related settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeStreamStorageConfigurationOutput:
    out: DescribeStreamStorageConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamName") is not None:
        out["stream_name"] = data["StreamName"]
    if data.get("StreamARN") is not None:
        out["stream_arn"] = data["StreamARN"]
    if data.get("StreamStorageConfiguration") is not None:
        import capo_kinesis_video.types.stream_storage_configuration

        out["stream_storage_configuration"] = (
            capo_kinesis_video.types.stream_storage_configuration._deserialize_json(
                data["StreamStorageConfiguration"]
            )
        )
    return out
