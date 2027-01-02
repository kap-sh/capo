"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationScore``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean
    import capo_connect.types.double
    import capo_connect.types.evaluation_score_percentage
    import capo_connect.types.integer
    import capo_connect.types.performance_category_name


class EvaluationScore(TypedDict, closed=True):
    percentage: (
        "capo_connect.types.evaluation_score_percentage.EvaluationScorePercentage"
    )
    """<p>The score percentage for an item in a contact evaluation.</p>"""
    not_applicable: "capo_connect.types.boolean.Boolean"
    """<p>The flag to mark the item as not applicable for scoring.</p>"""
    automatic_fail: "capo_connect.types.boolean.Boolean"
    """<p>The flag that marks the item as automatic fail. If the item or a child item gets an automatic fail answer, this flag will be true.</p>"""
    applied_weight: NotRequired["capo_connect.types.double.Double"]
    """<p>Weight applied to this evaluation score.</p>"""
    earned_points: "capo_connect.types.integer.Integer"
    """<p>The points earned for the item.</p>"""
    max_base_point: "capo_connect.types.integer.Integer"
    """<p>The maximum base points possible for the item.</p>"""
    performance_category: NotRequired[
        "capo_connect.types.performance_category_name.PerformanceCategoryName"
    ]
    """<p>The performance category for the score.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationScore:
    out: EvaluationScore = {}  # type: ignore[typeddict-item]
    if data.get("Percentage") is not None:
        out["percentage"] = float(data["Percentage"])
    else:
        out["percentage"] = 0
    if data.get("NotApplicable") is not None:
        out["not_applicable"] = data["NotApplicable"]
    else:
        out["not_applicable"] = False
    if data.get("AutomaticFail") is not None:
        out["automatic_fail"] = data["AutomaticFail"]
    else:
        out["automatic_fail"] = False
    if data.get("AppliedWeight") is not None:
        out["applied_weight"] = float(data["AppliedWeight"])
    if data.get("EarnedPoints") is not None:
        out["earned_points"] = data["EarnedPoints"]
    else:
        out["earned_points"] = 0
    if data.get("MaxBasePoint") is not None:
        out["max_base_point"] = data["MaxBasePoint"]
    else:
        out["max_base_point"] = 0
    if data.get("PerformanceCategory") is not None:
        import capo_connect.types.performance_category_name

        out["performance_category"] = (
            capo_connect.types.performance_category_name._deserialize_json(
                data["PerformanceCategory"]
            )
        )
    return out
