"""Generated from Smithy shape ``com.amazonaws.connect#NumberCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.nullable_proficiency_limit_value
    import capo_connect.types.number_comparison_type
    import capo_connect.types.string


class NumberCondition(TypedDict, closed=True):
    field_name: NotRequired["capo_connect.types.string.String"]
    """<p>The name of the field in the number condition.</p>"""
    min_value: NotRequired[
        "capo_connect.types.nullable_proficiency_limit_value.NullableProficiencyLimitValue"
    ]
    """<p>The minValue to be used while evaluating the number condition.</p>"""
    max_value: NotRequired[
        "capo_connect.types.nullable_proficiency_limit_value.NullableProficiencyLimitValue"
    ]
    """<p>The maxValue to be used while evaluating the number condition.</p>"""
    comparison_type: NotRequired[
        "capo_connect.types.number_comparison_type.NumberComparisonType"
    ]
    """<p>The type of comparison to be made when evaluating the number condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NumberCondition) -> dict:
    out: dict = {}
    if "field_name" in value:
        out["FieldName"] = value["field_name"]
    if "min_value" in value:
        out["MinValue"] = value["min_value"]
    if "max_value" in value:
        out["MaxValue"] = value["max_value"]
    if "comparison_type" in value:
        import capo_connect.types.number_comparison_type

        out["ComparisonType"] = (
            capo_connect.types.number_comparison_type._serialize_json(
                value["comparison_type"]
            )
        )
    return out
