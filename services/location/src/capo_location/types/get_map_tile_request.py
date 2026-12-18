"""Generated from Smithy shape ``com.amazonaws.location#GetMapTileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.api_key
    import capo_location.types.resource_name
    import capo_location.types.sensitive_string


class GetMapTileRequest(TypedDict, closed=True):
    map_name: "capo_location.types.resource_name.ResourceName"
    """<p>The map resource to retrieve the map tiles from.</p>"""
    z: "capo_location.types.sensitive_string.SensitiveString"
    """<p>The zoom value for the map tile.</p>"""
    x: "capo_location.types.sensitive_string.SensitiveString"
    """<p>The X axis value for the map tile.</p>"""
    y: "capo_location.types.sensitive_string.SensitiveString"
    """<p>The Y axis value for the map tile. </p>"""
    key: NotRequired["capo_location.types.api_key.ApiKey"]
    """<p>The optional <a href="https://docs.aws.amazon.com/location/previous/developerguide/using-apikeys.html">API key</a> to authorize the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMapTileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMapTileRequest:
    out: GetMapTileRequest = {}  # type: ignore[typeddict-item]
    if data.get("MapName") is not None:
        out["map_name"] = data["MapName"]
    else:
        out["map_name"] = ""
    if data.get("Z") is not None:
        out["z"] = data["Z"]
    else:
        out["z"] = ""
    if data.get("X") is not None:
        out["x"] = data["X"]
    else:
        out["x"] = ""
    if data.get("Y") is not None:
        out["y"] = data["Y"]
    else:
        out["y"] = ""
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    return out


def redact_sensitive(value: GetMapTileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "z" in value:
        out["z"] = "*** Sensitive Data Redacted ***"
    if "x" in value:
        out["x"] = "*** Sensitive Data Redacted ***"
    if "y" in value:
        out["y"] = "*** Sensitive Data Redacted ***"
    if "key" in value:
        out["key"] = "*** Sensitive Data Redacted ***"
    return out
