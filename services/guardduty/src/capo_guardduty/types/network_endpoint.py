"""Generated from Smithy shape ``com.amazonaws.guardduty#NetworkEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.autonomous_system
    import capo_guardduty.types.integer
    import capo_guardduty.types.network_connection
    import capo_guardduty.types.network_geo_location
    import capo_guardduty.types.string


class NetworkEndpoint(TypedDict, closed=True):
    id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID of the network endpoint.</p>"""
    ip: NotRequired["capo_guardduty.types.string.String"]
    """<p>The IP address associated with the network endpoint.</p>"""
    domain: NotRequired["capo_guardduty.types.string.String"]
    """<p>The domain information for the network endpoint.</p>"""
    port: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The port number associated with the network endpoint.</p>"""
    location: NotRequired[
        "capo_guardduty.types.network_geo_location.NetworkGeoLocation"
    ]
    """<p>Information about the location of the network endpoint.</p>"""
    autonomous_system: NotRequired[
        "capo_guardduty.types.autonomous_system.AutonomousSystem"
    ]
    """<p>The Autonomous System (AS) of the network endpoint.</p>"""
    connection: NotRequired["capo_guardduty.types.network_connection.NetworkConnection"]
    """<p>Information about the network connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkEndpoint:
    out: NetworkEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("ip") is not None:
        out["ip"] = data["ip"]
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("location") is not None:
        import capo_guardduty.types.network_geo_location

        out["location"] = capo_guardduty.types.network_geo_location._deserialize_json(
            data["location"]
        )
    if data.get("autonomousSystem") is not None:
        import capo_guardduty.types.autonomous_system

        out["autonomous_system"] = (
            capo_guardduty.types.autonomous_system._deserialize_json(
                data["autonomousSystem"]
            )
        )
    if data.get("connection") is not None:
        import capo_guardduty.types.network_connection

        out["connection"] = capo_guardduty.types.network_connection._deserialize_json(
            data["connection"]
        )
    return out
