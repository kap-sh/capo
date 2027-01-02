"""Generated from Smithy shape ``com.amazonaws.mediaconnect#StandardRouterOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface_arn
    import capo_mediaconnect.types.router_output_protocol
    import capo_mediaconnect.types.router_output_protocol_configuration


class StandardRouterOutputConfiguration(TypedDict, closed=True):
    network_interface_arn: (
        "capo_mediaconnect.types.router_network_interface_arn.RouterNetworkInterfaceArn"
    )
    """<p>The Amazon Resource Name (ARN) of the network interface associated with the standard router output.</p>"""
    protocol_configuration: "capo_mediaconnect.types.router_output_protocol_configuration.RouterOutputProtocolConfiguration"
    """<p>The configuration settings for the protocol used by the standard router output.</p>"""
    protocol: NotRequired[
        "capo_mediaconnect.types.router_output_protocol.RouterOutputProtocol"
    ]
    """<p>The protocol used by the standard router output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StandardRouterOutputConfiguration) -> dict:
    out: dict = {}
    out["networkInterfaceArn"] = value["network_interface_arn"]
    import capo_mediaconnect.types.router_output_protocol_configuration

    out["protocolConfiguration"] = (
        capo_mediaconnect.types.router_output_protocol_configuration._serialize_json(
            value["protocol_configuration"]
        )
    )
    if "protocol" in value:
        import capo_mediaconnect.types.router_output_protocol

        out["protocol"] = (
            capo_mediaconnect.types.router_output_protocol._serialize_json(
                value["protocol"]
            )
        )
    return out


def _deserialize_json(data: dict) -> StandardRouterOutputConfiguration:
    out: StandardRouterOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("networkInterfaceArn") is not None:
        out["network_interface_arn"] = data["networkInterfaceArn"]
    else:
        out["network_interface_arn"] = ""
    if data.get("protocolConfiguration") is not None:
        import capo_mediaconnect.types.router_output_protocol_configuration

        out["protocol_configuration"] = (
            capo_mediaconnect.types.router_output_protocol_configuration._deserialize_json(
                data["protocolConfiguration"]
            )
        )
    else:
        out["protocol_configuration"] = {"$unknown": {"name": ""}}
    if data.get("protocol") is not None:
        import capo_mediaconnect.types.router_output_protocol

        out["protocol"] = (
            capo_mediaconnect.types.router_output_protocol._deserialize_json(
                data["protocol"]
            )
        )
    return out
