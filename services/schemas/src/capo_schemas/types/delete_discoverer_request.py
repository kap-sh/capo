"""Generated from Smithy shape ``com.amazonaws.schemas#DeleteDiscovererRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class DeleteDiscovererRequest(TypedDict, closed=True):
    discoverer_id: "capo_schemas.types.__string.__string"
    """<p>The ID of the discoverer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDiscovererRequest) -> dict:
    out: dict = {}
    return out
