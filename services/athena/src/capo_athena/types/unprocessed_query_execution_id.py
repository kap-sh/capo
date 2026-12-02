"""Generated from Smithy shape ``com.amazonaws.athena#UnprocessedQueryExecutionId``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.error_code
    import capo_athena.types.error_message
    import capo_athena.types.query_execution_id


class UnprocessedQueryExecutionId(TypedDict, closed=True):
    query_execution_id: NotRequired[
        "capo_athena.types.query_execution_id.QueryExecutionId"
    ]
    """<p>The unique identifier of the query execution.</p>"""
    error_code: NotRequired["capo_athena.types.error_code.ErrorCode"]
    """<p>The error code returned when the query execution failed to process, if applicable.</p>"""
    error_message: NotRequired["capo_athena.types.error_message.ErrorMessage"]
    """<p>The error message returned when the query execution failed to process, if applicable.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UnprocessedQueryExecutionId) -> dict:
    out: dict = {}
    if "query_execution_id" in value:
        out["QueryExecutionId"] = value["query_execution_id"]
    if "error_code" in value:
        out["ErrorCode"] = value["error_code"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_json(data: dict) -> UnprocessedQueryExecutionId:
    out: UnprocessedQueryExecutionId = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutionId") is not None:
        out["query_execution_id"] = data["QueryExecutionId"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
