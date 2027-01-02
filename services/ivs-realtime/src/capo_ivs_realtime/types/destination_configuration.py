"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#DestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.channel_destination_configuration
    import capo_ivs_realtime.types.destination_configuration_name
    import capo_ivs_realtime.types.s3_destination_configuration


class DestinationConfiguration(TypedDict, closed=True):
    name: NotRequired[
        "capo_ivs_realtime.types.destination_configuration_name.DestinationConfigurationName"
    ]
    """<p>Name that can be specified to help identify the destination.</p>"""
    channel: NotRequired[
        "capo_ivs_realtime.types.channel_destination_configuration.ChannelDestinationConfiguration"
    ]
    """<p>An IVS channel to be used for broadcasting, for server-side composition. Either a <code>channel</code> or an <code>s3</code> must be specified. </p>"""
    s3: NotRequired[
        "capo_ivs_realtime.types.s3_destination_configuration.S3DestinationConfiguration"
    ]
    """<p>An S3 storage configuration to be used for recording video data. Either a <code>channel</code> or an <code>s3</code> must be specified.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DestinationConfiguration) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "channel" in value:
        import capo_ivs_realtime.types.channel_destination_configuration

        out["channel"] = (
            capo_ivs_realtime.types.channel_destination_configuration._serialize_json(
                value["channel"]
            )
        )
    if "s3" in value:
        import capo_ivs_realtime.types.s3_destination_configuration

        out["s3"] = (
            capo_ivs_realtime.types.s3_destination_configuration._serialize_json(
                value["s3"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DestinationConfiguration:
    out: DestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("channel") is not None:
        import capo_ivs_realtime.types.channel_destination_configuration

        out["channel"] = (
            capo_ivs_realtime.types.channel_destination_configuration._deserialize_json(
                data["channel"]
            )
        )
    if data.get("s3") is not None:
        import capo_ivs_realtime.types.s3_destination_configuration

        out["s3"] = (
            capo_ivs_realtime.types.s3_destination_configuration._deserialize_json(
                data["s3"]
            )
        )
    return out
