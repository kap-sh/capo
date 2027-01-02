"""Generated from Smithy shape ``com.amazonaws.inspector2#ProjectPeriodicScanConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.frequency_expression
    import capo_inspector2.types.rule_set_categories


class ProjectPeriodicScanConfiguration(TypedDict, closed=True):
    frequency_expression: NotRequired[
        "capo_inspector2.types.frequency_expression.FrequencyExpression"
    ]
    """<p>The schedule expression for periodic scans, in cron format, applied to the project.</p>"""
    rule_set_categories: NotRequired[
        "capo_inspector2.types.rule_set_categories.RuleSetCategories"
    ]
    """<p>The categories of security rules applied during periodic scans for the project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProjectPeriodicScanConfiguration:
    out: ProjectPeriodicScanConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("frequencyExpression") is not None:
        out["frequency_expression"] = data["frequencyExpression"]
    if data.get("ruleSetCategories") is not None:
        import capo_inspector2.types.rule_set_categories

        out["rule_set_categories"] = (
            capo_inspector2.types.rule_set_categories._deserialize_json(
                data["ruleSetCategories"]
            )
        )
    return out
