"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetQueryStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.get_query_state_request_query_id_string


class GetQueryStateRequest(TypedDict, closed=True):
    query_id: "capo_lakeformation.types.get_query_state_request_query_id_string.GetQueryStateRequestQueryIdString"
    """<p>The ID of the plan query operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetQueryStateRequest) -> dict:
    out: dict = {}
    out["QueryId"] = value["query_id"]
    return out
