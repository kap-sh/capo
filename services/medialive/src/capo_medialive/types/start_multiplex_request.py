"""Generated from Smithy shape ``com.amazonaws.medialive#StartMultiplexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class StartMultiplexRequest(TypedDict, closed=True):
    multiplex_id: "capo_medialive.types.__string.__string"
    """The ID of the multiplex."""


# --- restJson1 ser/de ---
def _serialize_json(value: StartMultiplexRequest) -> dict:
    out: dict = {}
    return out
