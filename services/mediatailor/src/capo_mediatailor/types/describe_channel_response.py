"""Generated from Smithy shape ``com.amazonaws.mediatailor#DescribeChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_mediatailor.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.__timestamp_unix
    import capo_mediatailor.types.audiences
    import capo_mediatailor.types.channel_state
    import capo_mediatailor.types.log_configuration_for_channel
    import capo_mediatailor.types.response_outputs
    import capo_mediatailor.types.slate_source
    import capo_mediatailor.types.time_shift_configuration


class DescribeChannelResponse(TypedDict, closed=True):
    arn: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The ARN of the channel.</p>"""
    channel_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the channel.</p>"""
    channel_state: NotRequired["capo_mediatailor.types.channel_state.ChannelState"]
    """<p>Indicates whether the channel is in a running state or not.</p>"""
    creation_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The timestamp of when the channel was created.</p>"""
    filler_slate: NotRequired["capo_mediatailor.types.slate_source.SlateSource"]
    """<p>Contains information about the slate used to fill gaps between programs in the schedule.</p>"""
    last_modified_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The timestamp of when the channel was last modified.</p>"""
    outputs: NotRequired["capo_mediatailor.types.response_outputs.ResponseOutputs"]
    """<p>The channel's output properties.</p>"""
    playback_mode: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The channel's playback mode.</p>"""
    tags: NotRequired["capo_mediatailor.types.__map_of__string.__mapOf__string"]
    """<p>The tags assigned to the channel. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>"""
    tier: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The channel's tier.</p>"""
    log_configuration: "capo_mediatailor.types.log_configuration_for_channel.LogConfigurationForChannel"
    """<p>The log configuration for the channel.</p>"""
    time_shift_configuration: NotRequired[
        "capo_mediatailor.types.time_shift_configuration.TimeShiftConfiguration"
    ]
    """<p> The time-shifted viewing configuration for the channel. </p>"""
    audiences: NotRequired["capo_mediatailor.types.audiences.Audiences"]
    """<p>The list of audiences defined in channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeChannelResponse:
    out: DescribeChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("ChannelState") is not None:
        import capo_mediatailor.types.channel_state

        out["channel_state"] = capo_mediatailor.types.channel_state._deserialize_json(
            data["ChannelState"]
        )
    if data.get("CreationTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["creation_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("FillerSlate") is not None:
        import capo_mediatailor.types.slate_source

        out["filler_slate"] = capo_mediatailor.types.slate_source._deserialize_json(
            data["FillerSlate"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["last_modified_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["LastModifiedTime"]
            )
        )
    if data.get("Outputs") is not None:
        import capo_mediatailor.types.response_outputs

        out["outputs"] = capo_mediatailor.types.response_outputs._deserialize_json(
            data["Outputs"]
        )
    if data.get("PlaybackMode") is not None:
        out["playback_mode"] = data["PlaybackMode"]
    if data.get("tags") is not None:
        import capo_mediatailor.types.__map_of__string

        out["tags"] = capo_mediatailor.types.__map_of__string._deserialize_json(
            data["tags"]
        )
    if data.get("Tier") is not None:
        out["tier"] = data["Tier"]
    if data.get("LogConfiguration") is not None:
        import capo_mediatailor.types.log_configuration_for_channel

        out["log_configuration"] = (
            capo_mediatailor.types.log_configuration_for_channel._deserialize_json(
                data["LogConfiguration"]
            )
        )
    else:
        raise DeserializationError("DescribeChannelResponse.log_configuration required")
    if data.get("TimeShiftConfiguration") is not None:
        import capo_mediatailor.types.time_shift_configuration

        out["time_shift_configuration"] = (
            capo_mediatailor.types.time_shift_configuration._deserialize_json(
                data["TimeShiftConfiguration"]
            )
        )
    if data.get("Audiences") is not None:
        import capo_mediatailor.types.audiences

        out["audiences"] = capo_mediatailor.types.audiences._deserialize_json(
            data["Audiences"]
        )
    return out
