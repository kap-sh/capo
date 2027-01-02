"""Generated from Smithy shape ``com.amazonaws.dataexchange#GetDataSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.id


class GetDataSetRequest(TypedDict, closed=True):
    data_set_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a data set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataSetRequest) -> dict:
    out: dict = {}
    return out
