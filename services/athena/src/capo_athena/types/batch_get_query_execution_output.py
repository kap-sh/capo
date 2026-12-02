"""Generated from Smithy shape ``com.amazonaws.athena#BatchGetQueryExecutionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution_list
    import capo_athena.types.unprocessed_query_execution_id_list


class BatchGetQueryExecutionOutput(TypedDict, closed=True):
    query_executions: NotRequired[
        "capo_athena.types.query_execution_list.QueryExecutionList"
    ]
    """<p>Information about a query execution.</p>"""
    unprocessed_query_execution_ids: NotRequired[
        "capo_athena.types.unprocessed_query_execution_id_list.UnprocessedQueryExecutionIdList"
    ]
    """<p>Information about the query executions that failed to run.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetQueryExecutionOutput) -> dict:
    out: dict = {}
    if "query_executions" in value:
        import capo_athena.types.query_execution_list

        out["QueryExecutions"] = capo_athena.types.query_execution_list.serialize_json(
            value["query_executions"]
        )
    if "unprocessed_query_execution_ids" in value:
        import capo_athena.types.unprocessed_query_execution_id_list

        out["UnprocessedQueryExecutionIds"] = (
            capo_athena.types.unprocessed_query_execution_id_list.serialize_json(
                value["unprocessed_query_execution_ids"]
            )
        )
    return out


def deserialize_json(data: dict) -> BatchGetQueryExecutionOutput:
    out: BatchGetQueryExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutions") is not None:
        import capo_athena.types.query_execution_list

        out["query_executions"] = (
            capo_athena.types.query_execution_list.deserialize_json(
                data["QueryExecutions"]
            )
        )
    if data.get("UnprocessedQueryExecutionIds") is not None:
        import capo_athena.types.unprocessed_query_execution_id_list

        out["unprocessed_query_execution_ids"] = (
            capo_athena.types.unprocessed_query_execution_id_list.deserialize_json(
                data["UnprocessedQueryExecutionIds"]
            )
        )
    return out
