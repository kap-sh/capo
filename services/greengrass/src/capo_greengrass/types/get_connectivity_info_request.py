"""Generated from Smithy shape ``com.amazonaws.greengrass#GetConnectivityInfoRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetConnectivityInfoRequest(TypedDict, closed=True):
    thing_name: "capo_greengrass.types.__string.__string"
    """The thing name."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConnectivityInfoRequest) -> dict:
    out: dict = {}
    return out
