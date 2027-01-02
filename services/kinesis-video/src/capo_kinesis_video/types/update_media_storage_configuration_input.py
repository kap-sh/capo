"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UpdateMediaStorageConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.media_storage_configuration
    import capo_kinesis_video.types.resource_arn


class UpdateMediaStorageConfigurationInput(TypedDict, closed=True):
    channel_arn: "capo_kinesis_video.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the channel.</p>"""
    media_storage_configuration: (
        "capo_kinesis_video.types.media_storage_configuration.MediaStorageConfiguration"
    )
    """<p>A structure that encapsulates, or contains, the media storage configuration properties.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMediaStorageConfigurationInput) -> dict:
    out: dict = {}
    out["ChannelARN"] = value["channel_arn"]
    import capo_kinesis_video.types.media_storage_configuration

    out["MediaStorageConfiguration"] = (
        capo_kinesis_video.types.media_storage_configuration._serialize_json(
            value["media_storage_configuration"]
        )
    )
    return out
