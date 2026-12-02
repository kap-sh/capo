"""Generated from Smithy shape ``com.amazonaws.lakeformation#CellFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.name_string
    import capo_lakeformation.types.predicate_string


class CellFilter(TypedDict, closed=True):
    column_name: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The name of the column.</p>"""
    row_filter_expression: NotRequired[
        "capo_lakeformation.types.predicate_string.PredicateString"
    ]
    """<p>The filter expression for the column.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CellFilter) -> dict:
    out: dict = {}
    if "column_name" in value:
        out["ColumnName"] = value["column_name"]
    if "row_filter_expression" in value:
        out["RowFilterExpression"] = value["row_filter_expression"]
    return out


def deserialize_json(data: dict) -> CellFilter:
    out: CellFilter = {}  # type: ignore[typeddict-item]
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    if data.get("RowFilterExpression") is not None:
        out["row_filter_expression"] = data["RowFilterExpression"]
    return out
