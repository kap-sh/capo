"""Generated from Smithy shape ``com.amazonaws.securityagent#HttpVerification``."""

from typing_extensions import NotRequired, TypedDict


class HttpVerification(TypedDict, closed=True):
    token: NotRequired["str"]
    """<p>The verification token to serve at the specified route path.</p>"""
    route_path: NotRequired["str"]
    """<p>The HTTP route path where the verification token must be served.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HttpVerification:
    out: HttpVerification = {}  # type: ignore[typeddict-item]
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("routePath") is not None:
        out["route_path"] = data["routePath"]
    return out
