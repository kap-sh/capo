"""Generated from Smithy shape ``com.amazonaws.panorama#NtpStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.ip_address
    import capo_panorama.types.network_connection_status
    import capo_panorama.types.ntp_server_name


class NtpStatus(TypedDict, closed=True):
    connection_status: NotRequired[
        "capo_panorama.types.network_connection_status.NetworkConnectionStatus"
    ]
    """<p>The connection's status.</p>"""
    ip_address: NotRequired["capo_panorama.types.ip_address.IpAddress"]
    """<p>The IP address of the server.</p>"""
    ntp_server_name: NotRequired["capo_panorama.types.ntp_server_name.NtpServerName"]
    """<p>The domain name of the server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NtpStatus:
    out: NtpStatus = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionStatus") is not None:
        out["connection_status"] = data["ConnectionStatus"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("NtpServerName") is not None:
        out["ntp_server_name"] = data["NtpServerName"]
    return out
