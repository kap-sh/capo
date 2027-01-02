"""Generated from Smithy shape ``com.amazonaws.medialive#InputDestinationRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputDestinationRoute(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """The CIDR of the route."""
    gateway: NotRequired["capo_medialive.types.__string.__string"]
    """An optional gateway for the route."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDestinationRoute:
    out: InputDestinationRoute = {}  # type: ignore[typeddict-item]
    if data.get("cidr") is not None:
        out["cidr"] = data["cidr"]
    if data.get("gateway") is not None:
        out["gateway"] = data["gateway"]
    return out
