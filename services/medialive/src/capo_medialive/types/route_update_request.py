"""Generated from Smithy shape ``com.amazonaws.medialive#RouteUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class RouteUpdateRequest(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """A CIDR block for one Route."""
    gateway: NotRequired["capo_medialive.types.__string.__string"]
    """The IP address of the Gateway for this route, if applicable."""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteUpdateRequest) -> dict:
    out: dict = {}
    if "cidr" in value:
        out["cidr"] = value["cidr"]
    if "gateway" in value:
        out["gateway"] = value["gateway"]
    return out
