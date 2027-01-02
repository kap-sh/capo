"""Generated from Smithy shape ``com.amazonaws.medialive#Route``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class Route(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """A CIDR block for one Route."""
    gateway: NotRequired["capo_medialive.types.__string.__string"]
    """The IP address of the Gateway for this route, if applicable."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Route:
    out: Route = {}  # type: ignore[typeddict-item]
    if data.get("cidr") is not None:
        out["cidr"] = data["cidr"]
    if data.get("gateway") is not None:
        out["gateway"] = data["gateway"]
    return out
