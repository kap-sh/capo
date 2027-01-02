"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_mediaconnect.types.__map_of_string
    import capo_mediaconnect.types.destination_endpoint_arn_list
    import capo_mediaconnect.types.maintenance_configuration
    import capo_mediaconnect.types.maintenance_schedule
    import capo_mediaconnect.types.maintenance_schedule_type
    import capo_mediaconnect.types.maintenance_type
    import capo_mediaconnect.types.router_content_quality_analysis_configuration
    import capo_mediaconnect.types.router_content_quality_analysis_type
    import capo_mediaconnect.types.router_input_arn
    import capo_mediaconnect.types.router_input_configuration
    import capo_mediaconnect.types.router_input_messages
    import capo_mediaconnect.types.router_input_state
    import capo_mediaconnect.types.router_input_stream_details
    import capo_mediaconnect.types.router_input_tier
    import capo_mediaconnect.types.router_input_transit_encryption
    import capo_mediaconnect.types.router_input_type
    import capo_mediaconnect.types.routing_scope


class RouterInput(TypedDict, closed=True):
    name: "str"
    """<p>The name of the router input.</p>"""
    arn: "capo_mediaconnect.types.router_input_arn.RouterInputArn"
    """<p>The Amazon Resource Name (ARN) of the router input.</p>"""
    id: "str"
    """<p>The unique identifier of the router input.</p>"""
    state: "capo_mediaconnect.types.router_input_state.RouterInputState"
    """<p>The current state of the router input.</p>"""
    input_type: "capo_mediaconnect.types.router_input_type.RouterInputType"
    """<p>The type of the router input.</p>"""
    configuration: (
        "capo_mediaconnect.types.router_input_configuration.RouterInputConfiguration"
    )
    routed_outputs: "int"
    """<p>The number of router outputs associated with the router input.</p>"""
    maximum_routed_outputs: NotRequired["int"]
    """<p>The maximum number of outputs that can be simultaneously routed to this input.</p>"""
    region_name: "str"
    """<p>The Amazon Web Services Region where the router input is located.</p>"""
    availability_zone: "str"
    """<p>The Availability Zone of the router input.</p>"""
    maximum_bitrate: "int"
    """<p>The maximum bitrate for the router input.</p>"""
    tier: "capo_mediaconnect.types.router_input_tier.RouterInputTier"
    """<p>The tier level for the router input. The tier sets the maximum bitrate, in Mbps, for the router input. Valid values include the following:</p> <ul> <li> <p> <code>INPUT_20</code> – 20 Mbps</p> </li> <li> <p> <code>INPUT_50</code> – 50 Mbps</p> </li> <li> <p> <code>INPUT_100</code> – 100 Mbps</p> </li> <li> <p> <code>INPUT_250</code> – 250 Mbps</p> </li> <li> <p> <code>INPUT_500</code> – 500 Mbps</p> </li> </ul> <p>The 250 Mbps and 500 Mbps tiers are high-bitrate tiers that support TR-07 (JPEG XS) workflows.</p>"""
    routing_scope: "capo_mediaconnect.types.routing_scope.RoutingScope"
    """<p>Indicates whether the router input is configured for Regional or global routing.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the router input was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the router input was last updated.</p>"""
    messages: "capo_mediaconnect.types.router_input_messages.RouterInputMessages"
    """<p>The messages associated with the router input.</p>"""
    transit_encryption: "capo_mediaconnect.types.router_input_transit_encryption.RouterInputTransitEncryption"
    tags: "capo_mediaconnect.types.__map_of_string.__mapOfString"
    """<p>Key-value pairs that can be used to tag and organize this router input.</p>"""
    stream_details: (
        "capo_mediaconnect.types.router_input_stream_details.RouterInputStreamDetails"
    )
    ip_address: NotRequired["str"]
    """<p>The IP address of the router input.</p>"""
    maintenance_type: "capo_mediaconnect.types.maintenance_type.MaintenanceType"
    """<p>The type of maintenance configuration applied to this router input.</p>"""
    maintenance_configuration: (
        "capo_mediaconnect.types.maintenance_configuration.MaintenanceConfiguration"
    )
    """<p>The maintenance configuration settings applied to this router input.</p>"""
    maintenance_schedule_type: NotRequired[
        "capo_mediaconnect.types.maintenance_schedule_type.MaintenanceScheduleType"
    ]
    """<p>The type of maintenance schedule currently in effect for this router input.</p>"""
    maintenance_schedule: NotRequired[
        "capo_mediaconnect.types.maintenance_schedule.MaintenanceSchedule"
    ]
    """<p>The current maintenance schedule details for this router input.</p>"""
    content_quality_analysis_type: NotRequired[
        "capo_mediaconnect.types.router_content_quality_analysis_type.RouterContentQualityAnalysisType"
    ]
    """<p>The type of content quality analysis applied to the router input.</p>"""
    content_quality_analysis_configuration: NotRequired[
        "capo_mediaconnect.types.router_content_quality_analysis_configuration.RouterContentQualityAnalysisConfiguration"
    ]
    """<p>The content quality analysis configuration for the router input.</p>"""
    associated_destination_endpoint_arns: NotRequired[
        "capo_mediaconnect.types.destination_endpoint_arn_list.DestinationEndpointArnList"
    ]
    """<p>The Amazon Resource Names (ARNs) of one or more destination endpoints that are associated with this router input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouterInput:
    out: RouterInput = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("state") is not None:
        import capo_mediaconnect.types.router_input_state

        out["state"] = capo_mediaconnect.types.router_input_state._deserialize_json(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_mediaconnect.types.router_input_state.RouterInputState", ""
        )
    if data.get("inputType") is not None:
        import capo_mediaconnect.types.router_input_type

        out["input_type"] = capo_mediaconnect.types.router_input_type._deserialize_json(
            data["inputType"]
        )
    else:
        import typing

        out["input_type"] = typing.cast(
            "capo_mediaconnect.types.router_input_type.RouterInputType", ""
        )
    if data.get("configuration") is not None:
        import capo_mediaconnect.types.router_input_configuration

        out["configuration"] = (
            capo_mediaconnect.types.router_input_configuration._deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    if data.get("routedOutputs") is not None:
        out["routed_outputs"] = data["routedOutputs"]
    else:
        out["routed_outputs"] = 0
    if data.get("maximumRoutedOutputs") is not None:
        out["maximum_routed_outputs"] = data["maximumRoutedOutputs"]
    if data.get("regionName") is not None:
        out["region_name"] = data["regionName"]
    else:
        out["region_name"] = ""
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    else:
        out["availability_zone"] = ""
    if data.get("maximumBitrate") is not None:
        out["maximum_bitrate"] = data["maximumBitrate"]
    else:
        out["maximum_bitrate"] = 0
    if data.get("tier") is not None:
        import capo_mediaconnect.types.router_input_tier

        out["tier"] = capo_mediaconnect.types.router_input_tier._deserialize_json(
            data["tier"]
        )
    else:
        import typing

        out["tier"] = typing.cast(
            "capo_mediaconnect.types.router_input_tier.RouterInputTier", ""
        )
    if data.get("routingScope") is not None:
        import capo_mediaconnect.types.routing_scope

        out["routing_scope"] = capo_mediaconnect.types.routing_scope._deserialize_json(
            data["routingScope"]
        )
    else:
        import typing

        out["routing_scope"] = typing.cast(
            "capo_mediaconnect.types.routing_scope.RoutingScope", ""
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("messages") is not None:
        import capo_mediaconnect.types.router_input_messages

        out["messages"] = (
            capo_mediaconnect.types.router_input_messages._deserialize_json(
                data["messages"]
            )
        )
    else:
        out["messages"] = []
    if data.get("transitEncryption") is not None:
        import capo_mediaconnect.types.router_input_transit_encryption

        out["transit_encryption"] = (
            capo_mediaconnect.types.router_input_transit_encryption._deserialize_json(
                data["transitEncryption"]
            )
        )
    else:
        raise DeserializationError("RouterInput.transit_encryption required")
    if data.get("tags") is not None:
        import capo_mediaconnect.types.__map_of_string

        out["tags"] = capo_mediaconnect.types.__map_of_string._deserialize_json(
            data["tags"]
        )
    else:
        out["tags"] = {}
    if data.get("streamDetails") is not None:
        import capo_mediaconnect.types.router_input_stream_details

        out["stream_details"] = (
            capo_mediaconnect.types.router_input_stream_details._deserialize_json(
                data["streamDetails"]
            )
        )
    else:
        out["stream_details"] = {"$unknown": {"name": ""}}
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    if data.get("maintenanceType") is not None:
        import capo_mediaconnect.types.maintenance_type

        out["maintenance_type"] = (
            capo_mediaconnect.types.maintenance_type._deserialize_json(
                data["maintenanceType"]
            )
        )
    else:
        import typing

        out["maintenance_type"] = typing.cast(
            "capo_mediaconnect.types.maintenance_type.MaintenanceType", ""
        )
    if data.get("maintenanceConfiguration") is not None:
        import capo_mediaconnect.types.maintenance_configuration

        out["maintenance_configuration"] = (
            capo_mediaconnect.types.maintenance_configuration._deserialize_json(
                data["maintenanceConfiguration"]
            )
        )
    else:
        out["maintenance_configuration"] = {"$unknown": {"name": ""}}
    if data.get("maintenanceScheduleType") is not None:
        import capo_mediaconnect.types.maintenance_schedule_type

        out["maintenance_schedule_type"] = (
            capo_mediaconnect.types.maintenance_schedule_type._deserialize_json(
                data["maintenanceScheduleType"]
            )
        )
    if data.get("maintenanceSchedule") is not None:
        import capo_mediaconnect.types.maintenance_schedule

        out["maintenance_schedule"] = (
            capo_mediaconnect.types.maintenance_schedule._deserialize_json(
                data["maintenanceSchedule"]
            )
        )
    if data.get("contentQualityAnalysisType") is not None:
        import capo_mediaconnect.types.router_content_quality_analysis_type

        out["content_quality_analysis_type"] = (
            capo_mediaconnect.types.router_content_quality_analysis_type._deserialize_json(
                data["contentQualityAnalysisType"]
            )
        )
    if data.get("contentQualityAnalysisConfiguration") is not None:
        import capo_mediaconnect.types.router_content_quality_analysis_configuration

        out["content_quality_analysis_configuration"] = (
            capo_mediaconnect.types.router_content_quality_analysis_configuration._deserialize_json(
                data["contentQualityAnalysisConfiguration"]
            )
        )
    if data.get("associatedDestinationEndpointArns") is not None:
        import capo_mediaconnect.types.destination_endpoint_arn_list

        out["associated_destination_endpoint_arns"] = (
            capo_mediaconnect.types.destination_endpoint_arn_list._deserialize_json(
                data["associatedDestinationEndpointArns"]
            )
        )
    return out
