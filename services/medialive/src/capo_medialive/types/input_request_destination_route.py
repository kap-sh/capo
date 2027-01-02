"""Generated from Smithy shape ``com.amazonaws.medialive#InputRequestDestinationRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputRequestDestinationRoute(TypedDict, closed=True):
    cidr: NotRequired["capo_medialive.types.__string.__string"]
    """The CIDR of the route."""
    gateway: NotRequired["capo_medialive.types.__string.__string"]
    """An optional gateway for the route."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputRequestDestinationRoute) -> dict:
    out: dict = {}
    if "cidr" in value:
        out["cidr"] = value["cidr"]
    if "gateway" in value:
        out["gateway"] = value["gateway"]
    return out
