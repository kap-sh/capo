"""Generated from Smithy shape ``com.amazonaws.deadline#ParameterFilterExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.comparison_operator
    import capo_deadline.types.parameter_value
    import capo_deadline.types.string


class ParameterFilterExpression(TypedDict, closed=True):
    name: "capo_deadline.types.string.String"
    """The name of the parameter to filter on."""
    operator: "capo_deadline.types.comparison_operator.ComparisonOperator"
    """The type of comparison to use to filter results."""
    value: "capo_deadline.types.parameter_value.ParameterValue"
    """The parameter's value."""


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterFilterExpression) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_deadline.types.comparison_operator

    out["operator"] = capo_deadline.types.comparison_operator._serialize_json(
        value["operator"]
    )
    out["value"] = value["value"]
    return out
