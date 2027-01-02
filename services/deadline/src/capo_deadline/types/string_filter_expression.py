"""Generated from Smithy shape ``com.amazonaws.deadline#StringFilterExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.comparison_operator
    import capo_deadline.types.string
    import capo_deadline.types.string_filter


class StringFilterExpression(TypedDict, closed=True):
    name: "capo_deadline.types.string.String"
    """The field name to search."""
    operator: "capo_deadline.types.comparison_operator.ComparisonOperator"
    """The type of comparison to use for this search. Only `EQUAL` and `NOT_EQUAL` are supported."""
    value: "capo_deadline.types.string_filter.StringFilter"
    """The string to search for."""


# --- restJson1 ser/de ---
def _serialize_json(value: StringFilterExpression) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_deadline.types.comparison_operator

    out["operator"] = capo_deadline.types.comparison_operator._serialize_json(
        value["operator"]
    )
    out["value"] = value["value"]
    return out
