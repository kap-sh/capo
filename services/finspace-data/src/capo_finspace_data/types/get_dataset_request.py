"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.string_value_length1to255


class GetDatasetRequest(TypedDict, closed=True):
    dataset_id: (
        "capo_finspace_data.types.string_value_length1to255.StringValueLength1to255"
    )
    """<p>The unique identifier for a Dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDatasetRequest) -> dict:
    out: dict = {}
    return out
