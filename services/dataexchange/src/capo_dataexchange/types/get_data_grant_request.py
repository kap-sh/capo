"""Generated from Smithy shape ``com.amazonaws.dataexchange#GetDataGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.data_grant_id


class GetDataGrantRequest(TypedDict, closed=True):
    data_grant_id: "capo_dataexchange.types.data_grant_id.DataGrantId"
    """<p>The ID of the data grant.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataGrantRequest) -> dict:
    out: dict = {}
    return out
