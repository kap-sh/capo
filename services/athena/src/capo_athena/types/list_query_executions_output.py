"""Generated from Smithy shape ``com.amazonaws.athena#ListQueryExecutionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.query_execution_id_list
    import capo_athena.types.token


class ListQueryExecutionsOutput(TypedDict, closed=True):
    query_execution_ids: NotRequired[
        "capo_athena.types.query_execution_id_list.QueryExecutionIdList"
    ]
    """<p>The unique IDs of each query execution as an array of strings.</p>"""
    next_token: NotRequired["capo_athena.types.token.Token"]
    """<p>A token to be used by the next request if this request is truncated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListQueryExecutionsOutput) -> dict:
    out: dict = {}
    if "query_execution_ids" in value:
        import capo_athena.types.query_execution_id_list

        out["QueryExecutionIds"] = (
            capo_athena.types.query_execution_id_list.serialize_json(
                value["query_execution_ids"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListQueryExecutionsOutput:
    out: ListQueryExecutionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutionIds") is not None:
        import capo_athena.types.query_execution_id_list

        out["query_execution_ids"] = (
            capo_athena.types.query_execution_id_list.deserialize_json(
                data["QueryExecutionIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
