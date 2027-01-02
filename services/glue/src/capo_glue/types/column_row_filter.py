"""Generated from Smithy shape ``com.amazonaws.glue#ColumnRowFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.predicate_string


class ColumnRowFilter(TypedDict, closed=True):
    column_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>A string containing the name of the column.</p>"""
    row_filter_expression: NotRequired[
        "capo_glue.types.predicate_string.PredicateString"
    ]
    """<p>A string containing the row-level filter expression.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ColumnRowFilter:
    out: ColumnRowFilter = {}  # type: ignore[typeddict-item]
    if data.get("ColumnName") is not None:
        out["column_name"] = data["ColumnName"]
    if data.get("RowFilterExpression") is not None:
        out["row_filter_expression"] = data["RowFilterExpression"]
    return out
