"""Generated from Smithy shape ``com.amazonaws.groundstation#GetSatelliteRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class GetSatelliteRequest(TypedDict, closed=True):
    satellite_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of a satellite.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSatelliteRequest) -> dict:
    out: dict = {}
    return out
