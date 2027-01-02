"""Generated from Smithy shape ``com.amazonaws.panorama#NetworkStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.ethernet_status
    import capo_panorama.types.last_updated_time
    import capo_panorama.types.ntp_status


class NetworkStatus(TypedDict, closed=True):
    ethernet0_status: NotRequired["capo_panorama.types.ethernet_status.EthernetStatus"]
    """<p>The status of Ethernet port 0.</p>"""
    ethernet1_status: NotRequired["capo_panorama.types.ethernet_status.EthernetStatus"]
    """<p>The status of Ethernet port 1.</p>"""
    ntp_status: NotRequired["capo_panorama.types.ntp_status.NtpStatus"]
    """<p>Details about a network time protocol (NTP) server connection.</p>"""
    last_updated_time: NotRequired[
        "capo_panorama.types.last_updated_time.LastUpdatedTime"
    ]
    """<p>When the network status changed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkStatus:
    out: NetworkStatus = {}  # type: ignore[typeddict-item]
    if data.get("Ethernet0Status") is not None:
        import capo_panorama.types.ethernet_status

        out["ethernet0_status"] = capo_panorama.types.ethernet_status._deserialize_json(
            data["Ethernet0Status"]
        )
    if data.get("Ethernet1Status") is not None:
        import capo_panorama.types.ethernet_status

        out["ethernet1_status"] = capo_panorama.types.ethernet_status._deserialize_json(
            data["Ethernet1Status"]
        )
    if data.get("NtpStatus") is not None:
        import capo_panorama.types.ntp_status

        out["ntp_status"] = capo_panorama.types.ntp_status._deserialize_json(
            data["NtpStatus"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_panorama.types.last_updated_time

        out["last_updated_time"] = (
            capo_panorama.types.last_updated_time._deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    return out
