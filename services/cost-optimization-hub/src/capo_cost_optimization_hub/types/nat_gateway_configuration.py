"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#NatGatewayConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class NatGatewayConfiguration(TypedDict, closed=True):
    active_connection_count: NotRequired["int"]
    """<p>The number of active connections through the NAT Gateway.</p>"""
    packets_in_from_source: NotRequired["int"]
    """<p>The number of packets received from the source through the NAT Gateway.</p>"""
    packets_in_from_destination: NotRequired["int"]
    """<p>The number of packets received from the destination through the NAT Gateway.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> NatGatewayConfiguration:
    out: NatGatewayConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("activeConnectionCount") is not None:
        out["active_connection_count"] = data["activeConnectionCount"]
    if data.get("packetsInFromSource") is not None:
        out["packets_in_from_source"] = data["packetsInFromSource"]
    if data.get("packetsInFromDestination") is not None:
        out["packets_in_from_destination"] = data["packetsInFromDestination"]
    return out
