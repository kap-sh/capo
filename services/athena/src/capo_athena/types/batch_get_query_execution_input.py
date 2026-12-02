"""Generated from Smithy shape ``com.amazonaws.athena#BatchGetQueryExecutionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id_list


class BatchGetQueryExecutionInput(TypedDict, closed=True):
    query_execution_ids: (
        "capo_athena.types.query_execution_id_list.QueryExecutionIdList"
    )
    """<p>An array of query execution IDs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetQueryExecutionInput) -> dict:
    out: dict = {}
    import capo_athena.types.query_execution_id_list

    out["QueryExecutionIds"] = capo_athena.types.query_execution_id_list.serialize_json(
        value["query_execution_ids"]
    )
    return out


def deserialize_json(data: dict) -> BatchGetQueryExecutionInput:
    out: BatchGetQueryExecutionInput = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutionIds") is not None:
        import capo_athena.types.query_execution_id_list

        out["query_execution_ids"] = (
            capo_athena.types.query_execution_id_list.deserialize_json(
                data["QueryExecutionIds"]
            )
        )
    else:
        out["query_execution_ids"] = []
    return out
