"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_input_destination
    import capo_medialive.types.__list_of_input_device_settings
    import capo_medialive.types.__list_of_input_source
    import capo_medialive.types.__list_of_media_connect_flow
    import capo_medialive.types.__string
    import capo_medialive.types.input_class
    import capo_medialive.types.input_network_location
    import capo_medialive.types.input_sdi_sources
    import capo_medialive.types.input_source_type
    import capo_medialive.types.input_state
    import capo_medialive.types.input_type
    import capo_medialive.types.multicast_settings
    import capo_medialive.types.router_input_settings
    import capo_medialive.types.smpte2110_receiver_group_settings
    import capo_medialive.types.srt_settings
    import capo_medialive.types.tags


class DescribeInputResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The Unique ARN of the input (generated, immutable)."""
    attached_channels: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of channel IDs that that input is attached to (currently an input can only be attached to one channel)."""
    destinations: NotRequired[
        "capo_medialive.types.__list_of_input_destination.__listOfInputDestination"
    ]
    """A list of the destinations of the input (PUSH-type)."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The generated ID of the input (unique for user account, immutable)."""
    input_class: NotRequired["capo_medialive.types.input_class.InputClass"]
    """STANDARD - MediaLive expects two sources to be connected to this input. If the channel is also STANDARD, both sources will be ingested. If the channel is SINGLE_PIPELINE, only the first source will be ingested; the second source will always be ignored, even if the first source fails. SINGLE_PIPELINE - You can connect only one source to this input. If the ChannelClass is also SINGLE_PIPELINE, this value is valid. If the ChannelClass is STANDARD, this value is not valid because the channel requires two sources in the input."""
    input_devices: NotRequired[
        "capo_medialive.types.__list_of_input_device_settings.__listOfInputDeviceSettings"
    ]
    """Settings for the input devices."""
    input_partner_ids: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of IDs for all Inputs which are partners of this one."""
    input_source_type: NotRequired[
        "capo_medialive.types.input_source_type.InputSourceType"
    ]
    """Certain pull input sources can be dynamic, meaning that they can have their URL's dynamically changes during input switch actions. Presently, this functionality only works with MP4_FILE and TS_FILE inputs."""
    media_connect_flows: NotRequired[
        "capo_medialive.types.__list_of_media_connect_flow.__listOfMediaConnectFlow"
    ]
    """A list of MediaConnect Flows for this input."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The user-assigned name (This is a mutable value)."""
    role_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The Amazon Resource Name (ARN) of the role this input assumes during and after creation."""
    security_groups: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of IDs for all the Input Security Groups attached to the input."""
    sources: NotRequired[
        "capo_medialive.types.__list_of_input_source.__listOfInputSource"
    ]
    """A list of the sources of the input (PULL-type)."""
    state: NotRequired["capo_medialive.types.input_state.InputState"]
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    type: NotRequired["capo_medialive.types.input_type.InputType"]
    srt_settings: NotRequired["capo_medialive.types.srt_settings.SrtSettings"]
    """The settings associated with an SRT input."""
    input_network_location: NotRequired[
        "capo_medialive.types.input_network_location.InputNetworkLocation"
    ]
    """The location of this input. AWS, for an input existing in the AWS Cloud, On-Prem for an input in a customer network."""
    multicast_settings: NotRequired[
        "capo_medialive.types.multicast_settings.MulticastSettings"
    ]
    """Multicast Input settings."""
    smpte2110_receiver_group_settings: NotRequired[
        "capo_medialive.types.smpte2110_receiver_group_settings.Smpte2110ReceiverGroupSettings"
    ]
    """Include this parameter if the input is a SMPTE 2110 input, to identify the stream sources for this input."""
    sdi_sources: NotRequired["capo_medialive.types.input_sdi_sources.InputSdiSources"]
    router_settings: NotRequired[
        "capo_medialive.types.router_input_settings.RouterInputSettings"
    ]
    """Information about any MediaConnect router association with this input."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInputResponse:
    out: DescribeInputResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("attachedChannels") is not None:
        import capo_medialive.types.__list_of__string

        out["attached_channels"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["attachedChannels"]
            )
        )
    if data.get("destinations") is not None:
        import capo_medialive.types.__list_of_input_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_input_destination._deserialize_json(
                data["destinations"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("inputClass") is not None:
        import capo_medialive.types.input_class

        out["input_class"] = capo_medialive.types.input_class._deserialize_json(
            data["inputClass"]
        )
    if data.get("inputDevices") is not None:
        import capo_medialive.types.__list_of_input_device_settings

        out["input_devices"] = (
            capo_medialive.types.__list_of_input_device_settings._deserialize_json(
                data["inputDevices"]
            )
        )
    if data.get("inputPartnerIds") is not None:
        import capo_medialive.types.__list_of__string

        out["input_partner_ids"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["inputPartnerIds"]
            )
        )
    if data.get("inputSourceType") is not None:
        import capo_medialive.types.input_source_type

        out["input_source_type"] = (
            capo_medialive.types.input_source_type._deserialize_json(
                data["inputSourceType"]
            )
        )
    if data.get("mediaConnectFlows") is not None:
        import capo_medialive.types.__list_of_media_connect_flow

        out["media_connect_flows"] = (
            capo_medialive.types.__list_of_media_connect_flow._deserialize_json(
                data["mediaConnectFlows"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("securityGroups") is not None:
        import capo_medialive.types.__list_of__string

        out["security_groups"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["securityGroups"]
            )
        )
    if data.get("sources") is not None:
        import capo_medialive.types.__list_of_input_source

        out["sources"] = capo_medialive.types.__list_of_input_source._deserialize_json(
            data["sources"]
        )
    if data.get("state") is not None:
        import capo_medialive.types.input_state

        out["state"] = capo_medialive.types.input_state._deserialize_json(data["state"])
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._deserialize_json(data["tags"])
    if data.get("type") is not None:
        import capo_medialive.types.input_type

        out["type"] = capo_medialive.types.input_type._deserialize_json(data["type"])
    if data.get("srtSettings") is not None:
        import capo_medialive.types.srt_settings

        out["srt_settings"] = capo_medialive.types.srt_settings._deserialize_json(
            data["srtSettings"]
        )
    if data.get("inputNetworkLocation") is not None:
        import capo_medialive.types.input_network_location

        out["input_network_location"] = (
            capo_medialive.types.input_network_location._deserialize_json(
                data["inputNetworkLocation"]
            )
        )
    if data.get("multicastSettings") is not None:
        import capo_medialive.types.multicast_settings

        out["multicast_settings"] = (
            capo_medialive.types.multicast_settings._deserialize_json(
                data["multicastSettings"]
            )
        )
    if data.get("smpte2110ReceiverGroupSettings") is not None:
        import capo_medialive.types.smpte2110_receiver_group_settings

        out["smpte2110_receiver_group_settings"] = (
            capo_medialive.types.smpte2110_receiver_group_settings._deserialize_json(
                data["smpte2110ReceiverGroupSettings"]
            )
        )
    if data.get("sdiSources") is not None:
        import capo_medialive.types.input_sdi_sources

        out["sdi_sources"] = capo_medialive.types.input_sdi_sources._deserialize_json(
            data["sdiSources"]
        )
    if data.get("routerSettings") is not None:
        import capo_medialive.types.router_input_settings

        out["router_settings"] = (
            capo_medialive.types.router_input_settings._deserialize_json(
                data["routerSettings"]
            )
        )
    return out
