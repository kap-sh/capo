"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ChannelInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_name
    import capo_kinesis_video.types.channel_type
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.single_master_configuration
    import capo_kinesis_video.types.status
    import capo_kinesis_video.types.timestamp
    import capo_kinesis_video.types.version


class ChannelInfo(TypedDict, closed=True):
    channel_name: NotRequired["capo_kinesis_video.types.channel_name.ChannelName"]
    """<p>The name of the signaling channel.</p>"""
    channel_arn: NotRequired["capo_kinesis_video.types.resource_arn.ResourceARN"]
    """<p>The Amazon Resource Name (ARN) of the signaling channel.</p>"""
    channel_type: NotRequired["capo_kinesis_video.types.channel_type.ChannelType"]
    """<p>The type of the signaling channel.</p>"""
    channel_status: NotRequired["capo_kinesis_video.types.status.Status"]
    """<p>Current status of the signaling channel.</p>"""
    creation_time: NotRequired["capo_kinesis_video.types.timestamp.Timestamp"]
    """<p>The time at which the signaling channel was created.</p>"""
    single_master_configuration: NotRequired[
        "capo_kinesis_video.types.single_master_configuration.SingleMasterConfiguration"
    ]
    """<p>A structure that contains the configuration for the <code>SINGLE_MASTER</code> channel type.</p>"""
    version: NotRequired["capo_kinesis_video.types.version.Version"]
    """<p>The current version of the signaling channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelInfo:
    out: ChannelInfo = {}  # type: ignore[typeddict-item]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("ChannelARN") is not None:
        out["channel_arn"] = data["ChannelARN"]
    if data.get("ChannelType") is not None:
        import capo_kinesis_video.types.channel_type

        out["channel_type"] = capo_kinesis_video.types.channel_type._deserialize_json(
            data["ChannelType"]
        )
    if data.get("ChannelStatus") is not None:
        import capo_kinesis_video.types.status

        out["channel_status"] = capo_kinesis_video.types.status._deserialize_json(
            data["ChannelStatus"]
        )
    if data.get("CreationTime") is not None:
        import capo_kinesis_video.types.timestamp

        out["creation_time"] = capo_kinesis_video.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("SingleMasterConfiguration") is not None:
        import capo_kinesis_video.types.single_master_configuration

        out["single_master_configuration"] = (
            capo_kinesis_video.types.single_master_configuration._deserialize_json(
                data["SingleMasterConfiguration"]
            )
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
