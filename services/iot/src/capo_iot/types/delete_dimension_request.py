"""Generated from Smithy shape ``com.amazonaws.iot#DeleteDimensionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.dimension_name


class DeleteDimensionRequest(TypedDict, closed=True):
    name: "capo_iot.types.dimension_name.DimensionName"
    """<p>The unique identifier for the dimension that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDimensionRequest) -> dict:
    out: dict = {}
    return out
