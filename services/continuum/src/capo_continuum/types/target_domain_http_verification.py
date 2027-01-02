"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainHttpVerification``."""

from typing_extensions import NotRequired, TypedDict


class TargetDomainHttpVerification(TypedDict, closed=True):
    token: NotRequired["str"]
    """<p>Token used to verify domain ownership.</p>"""
    route_path: NotRequired["str"]
    """<p>Route path where verification token should be placed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetDomainHttpVerification:
    out: TargetDomainHttpVerification = {}  # type: ignore[typeddict-item]
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("routePath") is not None:
        out["route_path"] = data["routePath"]
    return out
