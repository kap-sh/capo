"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedDestinationEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mediaconnect.types.destination_endpoint_arn
    import capo_mediaconnect.types.destination_endpoint_connection_state
    import capo_mediaconnect.types.destination_endpoint_registration_state
    import capo_mediaconnect.types.destination_endpoint_type
    import capo_mediaconnect.types.endpoint_encryption_type
    import capo_mediaconnect.types.endpoint_lifecycle
    import capo_mediaconnect.types.resource_share_ownership
    import capo_mediaconnect.types.resource_share_state
    import capo_mediaconnect.types.source_endpoint_arn


class ListedDestinationEndpoint(TypedDict, closed=True):
    name: "str"
    """<p>The name of the destination endpoint.</p>"""
    arn: "capo_mediaconnect.types.destination_endpoint_arn.DestinationEndpointArn"
    """<p>The Amazon Resource Name (ARN) of the destination endpoint.</p>"""
    id: "str"
    """<p>The unique identifier of the destination endpoint.</p>"""
    destination_type: (
        "capo_mediaconnect.types.destination_endpoint_type.DestinationEndpointType"
    )
    """<p>The type of the destination endpoint. Valid values include the following:</p> <ul> <li> <p> <code>STANDARD</code> – A destination endpoint that represents an external destination over a standard protocol, such as RTP, RIST, or SRT.</p> </li> <li> <p> <code>ROUTER_INPUT</code> – A destination endpoint that represents a router input.</p> </li> </ul>"""
    region_name: "str"
    """<p>The name of the Amazon Web Services Region in which the destination endpoint is located.</p>"""
    availability_zone: NotRequired["str"]
    """<p>The Availability Zone in which the destination endpoint is located.</p>"""
    availability_zone_id: NotRequired["str"]
    """<p>The ID of the Availability Zone in which the destination endpoint is located.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the destination endpoint was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the destination endpoint was last updated.</p>"""
    lifecycle_management: "capo_mediaconnect.types.endpoint_lifecycle.EndpointLifecycle"
    """<p>The entity that manages the lifecycle of the destination endpoint.</p>"""
    message_count: "int"
    """<p>The number of status messages for the destination endpoint.</p>"""
    resource_share_ownership: (
        "capo_mediaconnect.types.resource_share_ownership.ResourceShareOwnership"
    )
    """<p>Indicates whether this account owns the destination endpoint or consumes it from another account through RAM.</p>"""
    resource_share_state: (
        "capo_mediaconnect.types.resource_share_state.ResourceShareState"
    )
    """<p>The sharing state of the destination endpoint.</p>"""
    registration_state: "capo_mediaconnect.types.destination_endpoint_registration_state.DestinationEndpointRegistrationState"
    """<p>The registration state of the destination endpoint. Valid values include the following:</p> <ul> <li> <p> <code>REGISTERED</code> – The destination endpoint is registered and ready to use.</p> </li> <li> <p> <code>REGISTERING</code> – MediaConnect is registering the destination endpoint.</p> </li> <li> <p> <code>DEREGISTERING</code> – MediaConnect is deregistering the destination endpoint.</p> </li> <li> <p> <code>REGISTRATION_FAILED</code> – MediaConnect couldn't register the destination endpoint.</p> </li> </ul>"""
    connection_state: "capo_mediaconnect.types.destination_endpoint_connection_state.DestinationEndpointConnectionState"
    """<p>The connection state of the destination endpoint. Valid values include the following:</p> <ul> <li> <p> <code>CONNECTED</code> – The destination endpoint is connected to a source endpoint.</p> </li> <li> <p> <code>DISCONNECTED</code> – The destination endpoint isn't connected to a source endpoint.</p> </li> <li> <p> <code>CONNECTING</code> – The destination endpoint is connecting to a source endpoint.</p> </li> <li> <p> <code>DISCONNECTING</code> – The destination endpoint is disconnecting from a source endpoint.</p> </li> </ul>"""
    decryption_type: NotRequired[
        "capo_mediaconnect.types.endpoint_encryption_type.EndpointEncryptionType"
    ]
    """<p>The type of decryption used for the destination endpoint connection.</p>"""
    connected_source: NotRequired[
        "capo_mediaconnect.types.source_endpoint_arn.SourceEndpointArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the source endpoint that is connected to the destination endpoint.</p>"""
    associated_resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the resource that is associated with the destination endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListedDestinationEndpoint:
    out: ListedDestinationEndpoint = {}  # type: ignore[typeddict-item]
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
    if data.get("destinationType") is not None:
        import capo_mediaconnect.types.destination_endpoint_type

        out["destination_type"] = (
            capo_mediaconnect.types.destination_endpoint_type._deserialize_json(
                data["destinationType"]
            )
        )
    else:
        import typing

        out["destination_type"] = typing.cast(
            "capo_mediaconnect.types.destination_endpoint_type.DestinationEndpointType",
            "",
        )
    if data.get("regionName") is not None:
        out["region_name"] = data["regionName"]
    else:
        out["region_name"] = ""
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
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
    if data.get("lifecycleManagement") is not None:
        import capo_mediaconnect.types.endpoint_lifecycle

        out["lifecycle_management"] = (
            capo_mediaconnect.types.endpoint_lifecycle._deserialize_json(
                data["lifecycleManagement"]
            )
        )
    else:
        import typing

        out["lifecycle_management"] = typing.cast(
            "capo_mediaconnect.types.endpoint_lifecycle.EndpointLifecycle", ""
        )
    if data.get("messageCount") is not None:
        out["message_count"] = data["messageCount"]
    else:
        out["message_count"] = 0
    if data.get("resourceShareOwnership") is not None:
        import capo_mediaconnect.types.resource_share_ownership

        out["resource_share_ownership"] = (
            capo_mediaconnect.types.resource_share_ownership._deserialize_json(
                data["resourceShareOwnership"]
            )
        )
    else:
        import typing

        out["resource_share_ownership"] = typing.cast(
            "capo_mediaconnect.types.resource_share_ownership.ResourceShareOwnership",
            "",
        )
    if data.get("resourceShareState") is not None:
        import capo_mediaconnect.types.resource_share_state

        out["resource_share_state"] = (
            capo_mediaconnect.types.resource_share_state._deserialize_json(
                data["resourceShareState"]
            )
        )
    else:
        import typing

        out["resource_share_state"] = typing.cast(
            "capo_mediaconnect.types.resource_share_state.ResourceShareState", ""
        )
    if data.get("registrationState") is not None:
        import capo_mediaconnect.types.destination_endpoint_registration_state

        out["registration_state"] = (
            capo_mediaconnect.types.destination_endpoint_registration_state._deserialize_json(
                data["registrationState"]
            )
        )
    else:
        import typing

        out["registration_state"] = typing.cast(
            "capo_mediaconnect.types.destination_endpoint_registration_state.DestinationEndpointRegistrationState",
            "",
        )
    if data.get("connectionState") is not None:
        import capo_mediaconnect.types.destination_endpoint_connection_state

        out["connection_state"] = (
            capo_mediaconnect.types.destination_endpoint_connection_state._deserialize_json(
                data["connectionState"]
            )
        )
    else:
        import typing

        out["connection_state"] = typing.cast(
            "capo_mediaconnect.types.destination_endpoint_connection_state.DestinationEndpointConnectionState",
            "",
        )
    if data.get("decryptionType") is not None:
        import capo_mediaconnect.types.endpoint_encryption_type

        out["decryption_type"] = (
            capo_mediaconnect.types.endpoint_encryption_type._deserialize_json(
                data["decryptionType"]
            )
        )
    if data.get("connectedSource") is not None:
        out["connected_source"] = data["connectedSource"]
    if data.get("associatedResourceArn") is not None:
        out["associated_resource_arn"] = data["associatedResourceArn"]
    return out
