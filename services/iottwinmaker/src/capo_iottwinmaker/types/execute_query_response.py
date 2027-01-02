"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ExecuteQueryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.column_descriptions
    import capo_iottwinmaker.types.next_token
    import capo_iottwinmaker.types.rows


class ExecuteQueryResponse(TypedDict, closed=True):
    column_descriptions: NotRequired[
        "capo_iottwinmaker.types.column_descriptions.ColumnDescriptions"
    ]
    """<p>A list of ColumnDescription objects.</p>"""
    rows: NotRequired["capo_iottwinmaker.types.rows.Rows"]
    """<p>Represents a single row in the query results.</p>"""
    next_token: NotRequired["capo_iottwinmaker.types.next_token.NextToken"]
    """<p>The string that specifies the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecuteQueryResponse:
    out: ExecuteQueryResponse = {}  # type: ignore[typeddict-item]
    if data.get("columnDescriptions") is not None:
        import capo_iottwinmaker.types.column_descriptions

        out["column_descriptions"] = (
            capo_iottwinmaker.types.column_descriptions._deserialize_json(
                data["columnDescriptions"]
            )
        )
    if data.get("rows") is not None:
        import capo_iottwinmaker.types.rows

        out["rows"] = capo_iottwinmaker.types.rows._deserialize_json(data["rows"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
