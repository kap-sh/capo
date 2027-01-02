"""Generated from Smithy shape ``com.amazonaws.mediatailor#DeleteSourceLocationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class DeleteSourceLocationRequest(TypedDict, closed=True):
    source_location_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the source location.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSourceLocationRequest) -> dict:
    out: dict = {}
    return out
