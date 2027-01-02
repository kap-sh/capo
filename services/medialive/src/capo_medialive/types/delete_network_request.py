"""Generated from Smithy shape ``com.amazonaws.medialive#DeleteNetworkRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DeleteNetworkRequest(TypedDict, closed=True):
    network_id: "capo_medialive.types.__string.__string"
    """The ID of the network."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteNetworkRequest) -> dict:
    out: dict = {}
    return out
