"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationAutomationRuleCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_automation_rule_category

EvaluationAutomationRuleCategoryList: TypeAlias = list[
    "capo_connect.types.evaluation_automation_rule_category.EvaluationAutomationRuleCategory"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationAutomationRuleCategoryList:
    import capo_connect.types.evaluation_automation_rule_category

    out: EvaluationAutomationRuleCategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_automation_rule_category._deserialize_json(
                item
            )
        )
    return out
