"""Generated from Smithy shape ``com.amazonaws.groundstation#EndpointDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.aws_ground_station_agent_endpoint
    import capo_groundstation.types.capability_health
    import capo_groundstation.types.capability_health_reason_list
    import capo_groundstation.types.dataflow_endpoint
    import capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details
    import capo_groundstation.types.security_details
    import capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details


class EndpointDetails(TypedDict, closed=True):
    security_details: NotRequired[
        "capo_groundstation.types.security_details.SecurityDetails"
    ]
    """<p>Endpoint security details including a list of subnets, a list of security groups and a role to connect streams to instances.</p>"""
    endpoint: NotRequired["capo_groundstation.types.dataflow_endpoint.DataflowEndpoint"]
    """<p>A dataflow endpoint.</p>"""
    aws_ground_station_agent_endpoint: NotRequired[
        "capo_groundstation.types.aws_ground_station_agent_endpoint.AwsGroundStationAgentEndpoint"
    ]
    """<p>An agent endpoint.</p>"""
    uplink_aws_ground_station_agent_endpoint: NotRequired[
        "capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details.UplinkAwsGroundStationAgentEndpointDetails"
    ]
    """<p>Definition for an uplink agent endpoint</p>"""
    downlink_aws_ground_station_agent_endpoint: NotRequired[
        "capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details.DownlinkAwsGroundStationAgentEndpointDetails"
    ]
    """<p>Definition for a downlink agent endpoint</p>"""
    health_status: NotRequired[
        "capo_groundstation.types.capability_health.CapabilityHealth"
    ]
    """<p>A dataflow endpoint health status. This field is ignored when calling <code>CreateDataflowEndpointGroup</code>.</p>"""
    health_reasons: NotRequired[
        "capo_groundstation.types.capability_health_reason_list.CapabilityHealthReasonList"
    ]
    """<p>Health reasons for a dataflow endpoint. This field is ignored when calling <code>CreateDataflowEndpointGroup</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointDetails) -> dict:
    out: dict = {}
    if "security_details" in value:
        import capo_groundstation.types.security_details

        out["securityDetails"] = (
            capo_groundstation.types.security_details._serialize_json(
                value["security_details"]
            )
        )
    if "endpoint" in value:
        import capo_groundstation.types.dataflow_endpoint

        out["endpoint"] = capo_groundstation.types.dataflow_endpoint._serialize_json(
            value["endpoint"]
        )
    if "aws_ground_station_agent_endpoint" in value:
        import capo_groundstation.types.aws_ground_station_agent_endpoint

        out["awsGroundStationAgentEndpoint"] = (
            capo_groundstation.types.aws_ground_station_agent_endpoint._serialize_json(
                value["aws_ground_station_agent_endpoint"]
            )
        )
    if "uplink_aws_ground_station_agent_endpoint" in value:
        import capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details

        out["uplinkAwsGroundStationAgentEndpoint"] = (
            capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details._serialize_json(
                value["uplink_aws_ground_station_agent_endpoint"]
            )
        )
    if "downlink_aws_ground_station_agent_endpoint" in value:
        import capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details

        out["downlinkAwsGroundStationAgentEndpoint"] = (
            capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details._serialize_json(
                value["downlink_aws_ground_station_agent_endpoint"]
            )
        )
    if "health_status" in value:
        import capo_groundstation.types.capability_health

        out["healthStatus"] = (
            capo_groundstation.types.capability_health._serialize_json(
                value["health_status"]
            )
        )
    if "health_reasons" in value:
        import capo_groundstation.types.capability_health_reason_list

        out["healthReasons"] = (
            capo_groundstation.types.capability_health_reason_list._serialize_json(
                value["health_reasons"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EndpointDetails:
    out: EndpointDetails = {}  # type: ignore[typeddict-item]
    if data.get("securityDetails") is not None:
        import capo_groundstation.types.security_details

        out["security_details"] = (
            capo_groundstation.types.security_details._deserialize_json(
                data["securityDetails"]
            )
        )
    if data.get("endpoint") is not None:
        import capo_groundstation.types.dataflow_endpoint

        out["endpoint"] = capo_groundstation.types.dataflow_endpoint._deserialize_json(
            data["endpoint"]
        )
    if data.get("awsGroundStationAgentEndpoint") is not None:
        import capo_groundstation.types.aws_ground_station_agent_endpoint

        out["aws_ground_station_agent_endpoint"] = (
            capo_groundstation.types.aws_ground_station_agent_endpoint._deserialize_json(
                data["awsGroundStationAgentEndpoint"]
            )
        )
    if data.get("uplinkAwsGroundStationAgentEndpoint") is not None:
        import capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details

        out["uplink_aws_ground_station_agent_endpoint"] = (
            capo_groundstation.types.uplink_aws_ground_station_agent_endpoint_details._deserialize_json(
                data["uplinkAwsGroundStationAgentEndpoint"]
            )
        )
    if data.get("downlinkAwsGroundStationAgentEndpoint") is not None:
        import capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details

        out["downlink_aws_ground_station_agent_endpoint"] = (
            capo_groundstation.types.downlink_aws_ground_station_agent_endpoint_details._deserialize_json(
                data["downlinkAwsGroundStationAgentEndpoint"]
            )
        )
    if data.get("healthStatus") is not None:
        import capo_groundstation.types.capability_health

        out["health_status"] = (
            capo_groundstation.types.capability_health._deserialize_json(
                data["healthStatus"]
            )
        )
    if data.get("healthReasons") is not None:
        import capo_groundstation.types.capability_health_reason_list

        out["health_reasons"] = (
            capo_groundstation.types.capability_health_reason_list._deserialize_json(
                data["healthReasons"]
            )
        )
    return out
