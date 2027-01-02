"""Generated from Smithy shape ``com.amazonaws.apigatewaymanagementapi#Identity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewaymanagementapi.types.__string


class Identity(TypedDict, closed=True):
    source_ip: NotRequired["capo_apigatewaymanagementapi.types.__string.__string"]
    """<p>The source IP address of the TCP connection making the request to API Gateway.</p>"""
    user_agent: NotRequired["capo_apigatewaymanagementapi.types.__string.__string"]
    """<p>The User Agent of the API caller.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Identity:
    out: Identity = {}  # type: ignore[typeddict-item]
    if data.get("sourceIp") is not None:
        out["source_ip"] = data["sourceIp"]
    if data.get("userAgent") is not None:
        out["user_agent"] = data["userAgent"]
    return out
