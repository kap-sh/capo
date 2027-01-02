"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#SocketAddress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.port_number


class SocketAddress(TypedDict, closed=True):
    ip_address: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The IP address for the socket address.</p>"""
    port: NotRequired["capo_global_accelerator.types.port_number.PortNumber"]
    """<p>The port for the socket address.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SocketAddress:
    out: SocketAddress = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    return out
