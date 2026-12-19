"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainHttpVerification``."""

from typing_extensions import NotRequired, TypedDict


class TargetDomainHttpVerification(TypedDict, closed=True):
    token: NotRequired["str"]
    """<p>Token used to verify domain ownership.</p>"""
    route_path: NotRequired["str"]
    """<p>Route path where verification token should be placed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TargetDomainHttpVerification) -> dict:
    out: dict = {}
    if "token" in value:
        out["token"] = value["token"]
    if "route_path" in value:
        out["routePath"] = value["route_path"]
    return out


def deserialize_json(data: dict) -> TargetDomainHttpVerification:
    out: TargetDomainHttpVerification = {}  # type: ignore[typeddict-item]
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("routePath") is not None:
        out["route_path"] = data["routePath"]
    return out
