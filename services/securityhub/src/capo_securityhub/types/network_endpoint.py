"""Generated from Smithy shape ``com.amazonaws.securityhub#NetworkEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.network_autonomous_system
    import capo_securityhub.types.network_connection
    import capo_securityhub.types.network_geo_location
    import capo_securityhub.types.non_empty_string


class NetworkEndpoint(TypedDict, closed=True):
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The identifier of the network endpoint involved in the attack sequence. </p>"""
    ip: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The IP address used in the network endpoint. </p>"""
    domain: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The domain information for the network endpoint. </p>"""
    port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The port number associated with the network endpoint. </p>"""
    location: NotRequired[
        "capo_securityhub.types.network_geo_location.NetworkGeoLocation"
    ]
    """<p> Information about the location of the network endpoint. </p>"""
    autonomous_system: NotRequired[
        "capo_securityhub.types.network_autonomous_system.NetworkAutonomousSystem"
    ]
    """<p> The Autonomous System Number (ASN) of the network endpoint. </p>"""
    connection: NotRequired[
        "capo_securityhub.types.network_connection.NetworkConnection"
    ]
    """<p> Information about the network connection. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkEndpoint) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "ip" in value:
        out["Ip"] = value["ip"]
    if "domain" in value:
        out["Domain"] = value["domain"]
    if "port" in value:
        out["Port"] = value["port"]
    if "location" in value:
        import capo_securityhub.types.network_geo_location

        out["Location"] = capo_securityhub.types.network_geo_location._serialize_json(
            value["location"]
        )
    if "autonomous_system" in value:
        import capo_securityhub.types.network_autonomous_system

        out["AutonomousSystem"] = (
            capo_securityhub.types.network_autonomous_system._serialize_json(
                value["autonomous_system"]
            )
        )
    if "connection" in value:
        import capo_securityhub.types.network_connection

        out["Connection"] = capo_securityhub.types.network_connection._serialize_json(
            value["connection"]
        )
    return out


def _deserialize_json(data: dict) -> NetworkEndpoint:
    out: NetworkEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Ip") is not None:
        out["ip"] = data["Ip"]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    if data.get("Location") is not None:
        import capo_securityhub.types.network_geo_location

        out["location"] = capo_securityhub.types.network_geo_location._deserialize_json(
            data["Location"]
        )
    if data.get("AutonomousSystem") is not None:
        import capo_securityhub.types.network_autonomous_system

        out["autonomous_system"] = (
            capo_securityhub.types.network_autonomous_system._deserialize_json(
                data["AutonomousSystem"]
            )
        )
    if data.get("Connection") is not None:
        import capo_securityhub.types.network_connection

        out["connection"] = capo_securityhub.types.network_connection._deserialize_json(
            data["Connection"]
        )
    return out
