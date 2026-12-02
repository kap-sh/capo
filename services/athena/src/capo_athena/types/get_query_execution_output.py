"""Generated from Smithy shape ``com.amazonaws.athena#GetQueryExecutionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution


class GetQueryExecutionOutput(TypedDict, closed=True):
    query_execution: NotRequired["capo_athena.types.query_execution.QueryExecution"]
    """<p>Information about the query execution.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetQueryExecutionOutput) -> dict:
    out: dict = {}
    if "query_execution" in value:
        import capo_athena.types.query_execution

        out["QueryExecution"] = capo_athena.types.query_execution.serialize_json(
            value["query_execution"]
        )
    return out


def deserialize_json(data: dict) -> GetQueryExecutionOutput:
    out: GetQueryExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecution") is not None:
        import capo_athena.types.query_execution

        out["query_execution"] = capo_athena.types.query_execution.deserialize_json(
            data["QueryExecution"]
        )
    return out
