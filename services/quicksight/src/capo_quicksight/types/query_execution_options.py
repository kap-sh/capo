"""Generated from Smithy shape ``com.amazonaws.quicksight#QueryExecutionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.query_execution_mode


class QueryExecutionOptions(TypedDict, closed=True):
    query_execution_mode: NotRequired[
        "capo_quicksight.types.query_execution_mode.QueryExecutionMode"
    ]
    """<p>A structure that describes the query execution mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QueryExecutionOptions) -> dict:
    out: dict = {}
    if "query_execution_mode" in value:
        import capo_quicksight.types.query_execution_mode

        out["QueryExecutionMode"] = (
            capo_quicksight.types.query_execution_mode._serialize_json(
                value["query_execution_mode"]
            )
        )
    return out


def _deserialize_json(data: dict) -> QueryExecutionOptions:
    out: QueryExecutionOptions = {}  # type: ignore[typeddict-item]
    if data.get("QueryExecutionMode") is not None:
        import capo_quicksight.types.query_execution_mode

        out["query_execution_mode"] = (
            capo_quicksight.types.query_execution_mode._deserialize_json(
                data["QueryExecutionMode"]
            )
        )
    return out
