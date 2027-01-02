"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExecuteQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.columns_list
    import capo_iotsitewise.types.execute_query_next_token
    import capo_iotsitewise.types.rows


class ExecuteQueryResponse(TypedDict, closed=True):
    columns: NotRequired["capo_iotsitewise.types.columns_list.ColumnsList"]
    """<p>Represents a single column in the query results.</p>"""
    rows: NotRequired["capo_iotsitewise.types.rows.Rows"]
    """<p>Represents a single row in the query results.</p>"""
    next_token: NotRequired[
        "capo_iotsitewise.types.execute_query_next_token.ExecuteQueryNextToken"
    ]
    """<p>The string that specifies the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecuteQueryResponse:
    out: ExecuteQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("columns") is not None:
        import capo_iotsitewise.types.columns_list

        out["columns"] = capo_iotsitewise.types.columns_list._deserialize_json(
            data["columns"]
        )
    if data.get("rows") is not None:
        import capo_iotsitewise.types.rows

        out["rows"] = capo_iotsitewise.types.rows._deserialize_json(data["rows"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
