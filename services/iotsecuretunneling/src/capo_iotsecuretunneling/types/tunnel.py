"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#Tunnel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.connection_state
    import capo_iotsecuretunneling.types.date_type
    import capo_iotsecuretunneling.types.description
    import capo_iotsecuretunneling.types.destination_config
    import capo_iotsecuretunneling.types.tag_list
    import capo_iotsecuretunneling.types.timeout_config
    import capo_iotsecuretunneling.types.tunnel_arn
    import capo_iotsecuretunneling.types.tunnel_id
    import capo_iotsecuretunneling.types.tunnel_status


class Tunnel(TypedDict, closed=True):
    tunnel_id: NotRequired["capo_iotsecuretunneling.types.tunnel_id.TunnelId"]
    """<p>A unique alpha-numeric ID that identifies a tunnel.</p>"""
    tunnel_arn: NotRequired["capo_iotsecuretunneling.types.tunnel_arn.TunnelArn"]
    """<p>The Amazon Resource Name (ARN) of a tunnel.</p>"""
    status: NotRequired["capo_iotsecuretunneling.types.tunnel_status.TunnelStatus"]
    """<p>The status of a tunnel. Valid values are: Open and Closed.</p>"""
    source_connection_state: NotRequired[
        "capo_iotsecuretunneling.types.connection_state.ConnectionState"
    ]
    """<p>The connection state of the source application.</p>"""
    destination_connection_state: NotRequired[
        "capo_iotsecuretunneling.types.connection_state.ConnectionState"
    ]
    """<p>The connection state of the destination application.</p>"""
    description: NotRequired["capo_iotsecuretunneling.types.description.Description"]
    """<p>A description of the tunnel.</p>"""
    destination_config: NotRequired[
        "capo_iotsecuretunneling.types.destination_config.DestinationConfig"
    ]
    """<p>The destination configuration that specifies the thing name of the destination device and a service name that the local proxy uses to connect to the destination application.</p>"""
    timeout_config: NotRequired[
        "capo_iotsecuretunneling.types.timeout_config.TimeoutConfig"
    ]
    """<p>Timeout configuration for the tunnel.</p>"""
    tags: NotRequired["capo_iotsecuretunneling.types.tag_list.TagList"]
    """<p>A list of tag metadata associated with the secure tunnel.</p>"""
    created_at: NotRequired["capo_iotsecuretunneling.types.date_type.DateType"]
    """<p>The time when the tunnel was created.</p>"""
    last_updated_at: NotRequired["capo_iotsecuretunneling.types.date_type.DateType"]
    """<p>The last time the tunnel was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Tunnel:
    out: Tunnel = {}  # type: ignore[typeddict-item]
    if data.get("tunnelId") is not None:
        out["tunnel_id"] = data["tunnelId"]
    if data.get("tunnelArn") is not None:
        out["tunnel_arn"] = data["tunnelArn"]
    if data.get("status") is not None:
        import capo_iotsecuretunneling.types.tunnel_status

        out["status"] = (
            capo_iotsecuretunneling.types.tunnel_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("sourceConnectionState") is not None:
        import capo_iotsecuretunneling.types.connection_state

        out["source_connection_state"] = (
            capo_iotsecuretunneling.types.connection_state._deserialize_aws_json_1_1(
                data["sourceConnectionState"]
            )
        )
    if data.get("destinationConnectionState") is not None:
        import capo_iotsecuretunneling.types.connection_state

        out["destination_connection_state"] = (
            capo_iotsecuretunneling.types.connection_state._deserialize_aws_json_1_1(
                data["destinationConnectionState"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("destinationConfig") is not None:
        import capo_iotsecuretunneling.types.destination_config

        out["destination_config"] = (
            capo_iotsecuretunneling.types.destination_config._deserialize_aws_json_1_1(
                data["destinationConfig"]
            )
        )
    if data.get("timeoutConfig") is not None:
        import capo_iotsecuretunneling.types.timeout_config

        out["timeout_config"] = (
            capo_iotsecuretunneling.types.timeout_config._deserialize_aws_json_1_1(
                data["timeoutConfig"]
            )
        )
    if data.get("tags") is not None:
        import capo_iotsecuretunneling.types.tag_list

        out["tags"] = capo_iotsecuretunneling.types.tag_list._deserialize_aws_json_1_1(
            data["tags"]
        )
    if data.get("createdAt") is not None:
        import capo_iotsecuretunneling.types.date_type

        out["created_at"] = (
            capo_iotsecuretunneling.types.date_type._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iotsecuretunneling.types.date_type

        out["last_updated_at"] = (
            capo_iotsecuretunneling.types.date_type._deserialize_aws_json_1_1(
                data["lastUpdatedAt"]
            )
        )
    return out
