"""Generated from Smithy shape ``com.amazonaws.mediapackage#DeleteOriginEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__string


class DeleteOriginEndpointRequest(TypedDict, closed=True):
    id: "capo_mediapackage.types.__string.__string"
    """The ID of the OriginEndpoint to delete."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteOriginEndpointRequest) -> dict:
    out: dict = {}
    return out
