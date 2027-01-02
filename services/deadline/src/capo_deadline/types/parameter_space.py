"""Generated from Smithy shape ``com.amazonaws.deadline#ParameterSpace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.combination_expression
    import capo_deadline.types.step_parameter_list


class ParameterSpace(TypedDict, closed=True):
    parameters: "capo_deadline.types.step_parameter_list.StepParameterList"
    """The parameters to search for."""
    combination: NotRequired[
        "capo_deadline.types.combination_expression.CombinationExpression"
    ]
    """The combination expression to use in the search."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParameterSpace:
    out: ParameterSpace = {}  # type: ignore[typeddict-item]
    if data.get("parameters") is not None:
        import capo_deadline.types.step_parameter_list

        out["parameters"] = capo_deadline.types.step_parameter_list._deserialize_json(
            data["parameters"]
        )
    else:
        out["parameters"] = []
    if data.get("combination") is not None:
        out["combination"] = data["combination"]
    return out
