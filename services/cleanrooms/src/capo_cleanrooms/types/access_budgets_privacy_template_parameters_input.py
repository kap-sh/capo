"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AccessBudgetsPrivacyTemplateParametersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.budget_parameters
    import capo_cleanrooms.types.budgeted_resource_arn


class AccessBudgetsPrivacyTemplateParametersInput(TypedDict, closed=True):
    budget_parameters: "capo_cleanrooms.types.budget_parameters.BudgetParameters"
    """<p>An array of budget parameters that define the access budget configuration for the privacy template.</p>"""
    resource_arn: "capo_cleanrooms.types.budgeted_resource_arn.BudgetedResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource associated with this privacy budget template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccessBudgetsPrivacyTemplateParametersInput) -> dict:
    out: dict = {}
    import capo_cleanrooms.types.budget_parameters

    out["budgetParameters"] = capo_cleanrooms.types.budget_parameters._serialize_json(
        value["budget_parameters"]
    )
    out["resourceArn"] = value["resource_arn"]
    return out
