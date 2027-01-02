"""Generated from Smithy shape ``com.amazonaws.lakeformation#RowFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.all_rows_wildcard
    import capo_lakeformation.types.predicate_string


class RowFilter(TypedDict, closed=True):
    filter_expression: NotRequired[
        "capo_lakeformation.types.predicate_string.PredicateString"
    ]
    """<p>A filter expression.</p>"""
    all_rows_wildcard: NotRequired[
        "capo_lakeformation.types.all_rows_wildcard.AllRowsWildcard"
    ]
    """<p>A wildcard for all rows.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RowFilter) -> dict:
    out: dict = {}
    if "filter_expression" in value:
        out["FilterExpression"] = value["filter_expression"]
    if "all_rows_wildcard" in value:
        import capo_lakeformation.types.all_rows_wildcard

        out["AllRowsWildcard"] = (
            capo_lakeformation.types.all_rows_wildcard._serialize_json(
                value["all_rows_wildcard"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RowFilter:
    out: RowFilter = {}  # type: ignore[typeddict-item]
    if data.get("FilterExpression") is not None:
        out["filter_expression"] = data["FilterExpression"]
    if data.get("AllRowsWildcard") is not None:
        import capo_lakeformation.types.all_rows_wildcard

        out["all_rows_wildcard"] = (
            capo_lakeformation.types.all_rows_wildcard._deserialize_json(
                data["AllRowsWildcard"]
            )
        )
    return out
