"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationContactLensAnswerAnalysisDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_automation_rule_category_list


class EvaluationContactLensAnswerAnalysisDetails(TypedDict, closed=True):
    matched_rule_categories: NotRequired[
        "capo_connect.types.evaluation_automation_rule_category_list.EvaluationAutomationRuleCategoryList"
    ]
    """<p>A list of match rule categories.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationContactLensAnswerAnalysisDetails:
    out: EvaluationContactLensAnswerAnalysisDetails = {}  # type: ignore[typeddict-item]
    if data.get("MatchedRuleCategories") is not None:
        import capo_connect.types.evaluation_automation_rule_category_list

        out["matched_rule_categories"] = (
            capo_connect.types.evaluation_automation_rule_category_list._deserialize_json(
                data["MatchedRuleCategories"]
            )
        )
    return out
