"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PrivacyBudgetTemplateUpdateParameters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.access_budgets_privacy_template_update_parameters
    import capo_cleanrooms.types.differential_privacy_template_update_parameters


class PrivacyBudgetTemplateUpdateParametersDifferentialPrivacyMember(
    TypedDict, closed=True
):
    differentialPrivacy: "capo_cleanrooms.types.differential_privacy_template_update_parameters.DifferentialPrivacyTemplateUpdateParameters"


class PrivacyBudgetTemplateUpdateParametersAccessBudgetMember(TypedDict, closed=True):
    accessBudget: "capo_cleanrooms.types.access_budgets_privacy_template_update_parameters.AccessBudgetsPrivacyTemplateUpdateParameters"


PrivacyBudgetTemplateUpdateParameters: TypeAlias = (
    PrivacyBudgetTemplateUpdateParametersDifferentialPrivacyMember
    | PrivacyBudgetTemplateUpdateParametersAccessBudgetMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PrivacyBudgetTemplateUpdateParameters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrivacyBudgetTemplateUpdateParameters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "differentialPrivacy" in value:
        import capo_cleanrooms.types.differential_privacy_template_update_parameters

        return {
            "differentialPrivacy": capo_cleanrooms.types.differential_privacy_template_update_parameters._serialize_json(
                value["differentialPrivacy"]
            )
        }
    elif "accessBudget" in value:
        import capo_cleanrooms.types.access_budgets_privacy_template_update_parameters

        return {
            "accessBudget": capo_cleanrooms.types.access_budgets_privacy_template_update_parameters._serialize_json(
                value["accessBudget"]
            )
        }
    else:
        raise SerializationError(
            "PrivacyBudgetTemplateUpdateParameters: no variant present"
        )
