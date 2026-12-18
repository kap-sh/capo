"""Generated from Smithy shape ``com.amazonaws.athena#GetQueryResultStreamInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id
    import capo_athena.types.range_header_string


class GetQueryResultStreamInput(TypedDict, closed=True):
    query_execution_id: "capo_athena.types.query_execution_id.QueryExecutionId"
    """<p>The unique ID of the query execution.</p>"""
    range: NotRequired["capo_athena.types.range_header_string.RangeHeaderString"]
    """<p>An optional byte range header. Format: <code>bytes=N-M</code>. When specified, returns HTTP 206 with the requested byte slice.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetQueryResultStreamInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetQueryResultStreamInput:
    out: GetQueryResultStreamInput = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutionId") is not None:
        out["query_execution_id"] = data["QueryExecutionId"]
    else:
        out["query_execution_id"] = ""
    return out
