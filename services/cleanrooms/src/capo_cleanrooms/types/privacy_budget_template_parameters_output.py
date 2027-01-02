"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PrivacyBudgetTemplateParametersOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.access_budgets_privacy_template_parameters_output
    import capo_cleanrooms.types.differential_privacy_template_parameters_output


class PrivacyBudgetTemplateParametersOutputDifferentialPrivacyMember(
    TypedDict, closed=True
):
    differentialPrivacy: "capo_cleanrooms.types.differential_privacy_template_parameters_output.DifferentialPrivacyTemplateParametersOutput"


class PrivacyBudgetTemplateParametersOutputAccessBudgetMember(TypedDict, closed=True):
    accessBudget: "capo_cleanrooms.types.access_budgets_privacy_template_parameters_output.AccessBudgetsPrivacyTemplateParametersOutput"


PrivacyBudgetTemplateParametersOutput: TypeAlias = (
    PrivacyBudgetTemplateParametersOutputDifferentialPrivacyMember
    | PrivacyBudgetTemplateParametersOutputAccessBudgetMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrivacyBudgetTemplateParametersOutput:
    if data.get("differentialPrivacy") is not None:
        import capo_cleanrooms.types.differential_privacy_template_parameters_output

        return {
            "differentialPrivacy": capo_cleanrooms.types.differential_privacy_template_parameters_output._deserialize_json(
                data["differentialPrivacy"]
            )
        }
    elif data.get("accessBudget") is not None:
        import capo_cleanrooms.types.access_budgets_privacy_template_parameters_output

        return {
            "accessBudget": capo_cleanrooms.types.access_budgets_privacy_template_parameters_output._deserialize_json(
                data["accessBudget"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PrivacyBudgetTemplateParametersOutput: no recognized variant key"
        )
