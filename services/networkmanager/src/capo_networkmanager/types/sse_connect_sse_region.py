"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectSseRegion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.sse_connect_peer_health_status


class SseConnectSseRegion(TypedDict, closed=True):
    region_name: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The name of the Region.</p>"""
    peer_health_status: NotRequired[
        "capo_networkmanager.types.sse_connect_peer_health_status.SseConnectPeerHealthStatus"
    ]
    """<p>The health of the connection between the SSE connect and the SSE provider in the Region.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectSseRegion) -> dict:
    out: dict = {}
    if "region_name" in value:
        out["RegionName"] = value["region_name"]
    if "peer_health_status" in value:
        import capo_networkmanager.types.sse_connect_peer_health_status

        out["PeerHealthStatus"] = (
            capo_networkmanager.types.sse_connect_peer_health_status.serialize_json(
                value["peer_health_status"]
            )
        )
    return out


def deserialize_json(data: dict) -> SseConnectSseRegion:
    out: SseConnectSseRegion = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("PeerHealthStatus") is not None:
        import capo_networkmanager.types.sse_connect_peer_health_status

        out["peer_health_status"] = (
            capo_networkmanager.types.sse_connect_peer_health_status.deserialize_json(
                data["PeerHealthStatus"]
            )
        )
    return out
