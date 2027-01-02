"""Generated from Smithy shape ``com.amazonaws.continuum#GetCollectorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.collector_id


class GetCollectorInput(TypedDict, closed=True):
    collector_id: "capo_continuum.types.collector_id.CollectorId"
    """<p>The identifier of the collector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCollectorInput) -> dict:
    out: dict = {}
    return out
