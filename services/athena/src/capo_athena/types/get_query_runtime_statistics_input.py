"""Generated from Smithy shape ``com.amazonaws.athena#GetQueryRuntimeStatisticsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id


class GetQueryRuntimeStatisticsInput(TypedDict, closed=True):
    query_execution_id: "capo_athena.types.query_execution_id.QueryExecutionId"
    """<p>The unique ID of the query execution.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetQueryRuntimeStatisticsInput) -> dict:
    out: dict = {}
    return out
