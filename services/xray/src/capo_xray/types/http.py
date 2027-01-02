"""Generated from Smithy shape ``com.amazonaws.xray#Http``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_integer
    import capo_xray.types.string


class Http(TypedDict, closed=True):
    http_url: NotRequired["capo_xray.types.string.String"]
    """<p>The request URL.</p>"""
    http_status: NotRequired["capo_xray.types.nullable_integer.NullableInteger"]
    """<p>The response status.</p>"""
    http_method: NotRequired["capo_xray.types.string.String"]
    """<p>The request method.</p>"""
    user_agent: NotRequired["capo_xray.types.string.String"]
    """<p>The request's user agent string.</p>"""
    client_ip: NotRequired["capo_xray.types.string.String"]
    """<p>The IP address of the requestor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Http:
    out: Http = {}  # type: ignore[typeddict-item]
    if data.get("HttpURL") is not None:
        out["http_url"] = data["HttpURL"]
    if data.get("HttpStatus") is not None:
        out["http_status"] = data["HttpStatus"]
    if data.get("HttpMethod") is not None:
        out["http_method"] = data["HttpMethod"]
    if data.get("UserAgent") is not None:
        out["user_agent"] = data["UserAgent"]
    if data.get("ClientIp") is not None:
        out["client_ip"] = data["ClientIp"]
    return out
