"""Generated from Smithy shape ``com.amazonaws.connect#FilterV2StringCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.filter_v2_string_condition_comparison_operator


class FilterV2StringCondition(TypedDict, closed=True):
    comparison: NotRequired[
        "capo_connect.types.filter_v2_string_condition_comparison_operator.FilterV2StringConditionComparisonOperator"
    ]
    """<p> The string condition. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FilterV2StringCondition) -> dict:
    out: dict = {}
    if "comparison" in value:
        import capo_connect.types.filter_v2_string_condition_comparison_operator

        out["Comparison"] = (
            capo_connect.types.filter_v2_string_condition_comparison_operator._serialize_json(
                value["comparison"]
            )
        )
    return out
