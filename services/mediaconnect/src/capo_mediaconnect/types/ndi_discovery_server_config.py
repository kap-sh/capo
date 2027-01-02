"""Generated from Smithy shape ``com.amazonaws.mediaconnect#NdiDiscoveryServerConfig``."""

from typing_extensions import NotRequired, TypedDict


class NdiDiscoveryServerConfig(TypedDict, closed=True):
    discovery_server_address: NotRequired["str"]
    """<p>The unique network address of the NDI discovery server. </p>"""
    discovery_server_port: NotRequired["int"]
    """<p>The port for the NDI discovery server. Defaults to 5959 if a custom port isn't specified. </p>"""
    vpc_interface_adapter: NotRequired["str"]
    """<p>The identifier for the Virtual Private Cloud (VPC) network interface used by the flow. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NdiDiscoveryServerConfig) -> dict:
    out: dict = {}
    if "discovery_server_address" in value:
        out["discoveryServerAddress"] = value["discovery_server_address"]
    if "discovery_server_port" in value:
        out["discoveryServerPort"] = value["discovery_server_port"]
    if "vpc_interface_adapter" in value:
        out["vpcInterfaceAdapter"] = value["vpc_interface_adapter"]
    return out


def _deserialize_json(data: dict) -> NdiDiscoveryServerConfig:
    out: NdiDiscoveryServerConfig = {}  # type: ignore[typeddict-item]
    if data.get("discoveryServerAddress") is not None:
        out["discovery_server_address"] = data["discoveryServerAddress"]
    if data.get("discoveryServerPort") is not None:
        out["discovery_server_port"] = data["discoveryServerPort"]
    if data.get("vpcInterfaceAdapter") is not None:
        out["vpc_interface_adapter"] = data["vpcInterfaceAdapter"]
    return out
