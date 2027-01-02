"""Generated from Smithy shape ``com.amazonaws.mediaconnect#InterfaceRequest``."""

from typing_extensions import NotRequired, TypedDict


class InterfaceRequest(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p> The name of the VPC interface.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InterfaceRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    return out
