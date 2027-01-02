"""Generated from Smithy shape ``com.amazonaws.storagegateway#NetworkInterface``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.string


class NetworkInterface(TypedDict, closed=True):
    ipv4_address: NotRequired["capo_storage_gateway.types.string.string"]
    """<p>The Internet Protocol version 4 (IPv4) address of the interface.</p>"""
    mac_address: NotRequired["capo_storage_gateway.types.string.string"]
    """<p>The Media Access Control (MAC) address of the interface.</p> <note> <p>This is currently unsupported and will not be returned in output.</p> </note>"""
    ipv6_address: NotRequired["capo_storage_gateway.types.string.string"]
    """<p>The Internet Protocol version 6 (IPv6) address of the interface.</p> <note> <p>This element returns IPv6 addresses for all gateway types except FSx File Gateway.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NetworkInterface:
    out: NetworkInterface = {}  # type: ignore[typeddict-item]
    if data.get("Ipv4Address") is not None:
        out["ipv4_address"] = data["Ipv4Address"]
    if data.get("MacAddress") is not None:
        out["mac_address"] = data["MacAddress"]
    if data.get("Ipv6Address") is not None:
        out["ipv6_address"] = data["Ipv6Address"]
    return out
