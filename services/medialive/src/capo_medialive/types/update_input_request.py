"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateInputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_input_destination_request
    import capo_medialive.types.__list_of_input_device_request
    import capo_medialive.types.__list_of_input_source_request
    import capo_medialive.types.__list_of_media_connect_flow_request
    import capo_medialive.types.__string
    import capo_medialive.types.input_sdi_sources
    import capo_medialive.types.multicast_settings_update_request
    import capo_medialive.types.smpte2110_receiver_group_settings
    import capo_medialive.types.special_router_settings
    import capo_medialive.types.srt_settings_request


class UpdateInputRequest(TypedDict, closed=True):
    destinations: NotRequired[
        "capo_medialive.types.__list_of_input_destination_request.__listOfInputDestinationRequest"
    ]
    """Destination settings for PUSH type inputs."""
    input_devices: NotRequired[
        "capo_medialive.types.__list_of_input_device_request.__listOfInputDeviceRequest"
    ]
    """Settings for the devices."""
    input_id: "capo_medialive.types.__string.__string"
    """Unique ID of the input."""
    input_security_groups: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of security groups referenced by IDs to attach to the input."""
    media_connect_flows: NotRequired[
        "capo_medialive.types.__list_of_media_connect_flow_request.__listOfMediaConnectFlowRequest"
    ]
    """A list of the MediaConnect Flow ARNs that you want to use as the source of the input. You can specify as few as one Flow and presently, as many as two. The only requirement is when you have more than one is that each Flow is in a separate Availability Zone as this ensures your EML input is redundant to AZ issues."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Name of the input."""
    role_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The Amazon Resource Name (ARN) of the role this input assumes during and after creation."""
    sources: NotRequired[
        "capo_medialive.types.__list_of_input_source_request.__listOfInputSourceRequest"
    ]
    """The source URLs for a PULL-type input. Every PULL type input needs exactly two source URLs for redundancy. Only specify sources for PULL type Inputs. Leave Destinations empty."""
    srt_settings: NotRequired[
        "capo_medialive.types.srt_settings_request.SrtSettingsRequest"
    ]
    """The settings associated with an SRT input."""
    multicast_settings: NotRequired[
        "capo_medialive.types.multicast_settings_update_request.MulticastSettingsUpdateRequest"
    ]
    """Multicast Input settings."""
    smpte2110_receiver_group_settings: NotRequired[
        "capo_medialive.types.smpte2110_receiver_group_settings.Smpte2110ReceiverGroupSettings"
    ]
    """Include this parameter if the input is a SMPTE 2110 input, to identify the stream sources for this input."""
    sdi_sources: NotRequired["capo_medialive.types.input_sdi_sources.InputSdiSources"]
    special_router_settings: NotRequired[
        "capo_medialive.types.special_router_settings.SpecialRouterSettings"
    ]
    """When using MediaConnect Router as the source of a MediaLive input there's a special handoff that occurs when a router output is created. This group of settings is set on your behalf by the MediaConnect Router service using this set of settings. This setting object can only by used by that service."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateInputRequest) -> dict:
    out: dict = {}
    if "destinations" in value:
        import capo_medialive.types.__list_of_input_destination_request

        out["destinations"] = (
            capo_medialive.types.__list_of_input_destination_request._serialize_json(
                value["destinations"]
            )
        )
    if "input_devices" in value:
        import capo_medialive.types.__list_of_input_device_request

        out["inputDevices"] = (
            capo_medialive.types.__list_of_input_device_request._serialize_json(
                value["input_devices"]
            )
        )
    if "input_security_groups" in value:
        import capo_medialive.types.__list_of__string

        out["inputSecurityGroups"] = (
            capo_medialive.types.__list_of__string._serialize_json(
                value["input_security_groups"]
            )
        )
    if "media_connect_flows" in value:
        import capo_medialive.types.__list_of_media_connect_flow_request

        out["mediaConnectFlows"] = (
            capo_medialive.types.__list_of_media_connect_flow_request._serialize_json(
                value["media_connect_flows"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "sources" in value:
        import capo_medialive.types.__list_of_input_source_request

        out["sources"] = (
            capo_medialive.types.__list_of_input_source_request._serialize_json(
                value["sources"]
            )
        )
    if "srt_settings" in value:
        import capo_medialive.types.srt_settings_request

        out["srtSettings"] = capo_medialive.types.srt_settings_request._serialize_json(
            value["srt_settings"]
        )
    if "multicast_settings" in value:
        import capo_medialive.types.multicast_settings_update_request

        out["multicastSettings"] = (
            capo_medialive.types.multicast_settings_update_request._serialize_json(
                value["multicast_settings"]
            )
        )
    if "smpte2110_receiver_group_settings" in value:
        import capo_medialive.types.smpte2110_receiver_group_settings

        out["smpte2110ReceiverGroupSettings"] = (
            capo_medialive.types.smpte2110_receiver_group_settings._serialize_json(
                value["smpte2110_receiver_group_settings"]
            )
        )
    if "sdi_sources" in value:
        import capo_medialive.types.input_sdi_sources

        out["sdiSources"] = capo_medialive.types.input_sdi_sources._serialize_json(
            value["sdi_sources"]
        )
    if "special_router_settings" in value:
        import capo_medialive.types.special_router_settings

        out["specialRouterSettings"] = (
            capo_medialive.types.special_router_settings._serialize_json(
                value["special_router_settings"]
            )
        )
    return out
