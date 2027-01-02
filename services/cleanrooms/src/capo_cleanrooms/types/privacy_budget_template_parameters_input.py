"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PrivacyBudgetTemplateParametersInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.access_budgets_privacy_template_parameters_input
    import capo_cleanrooms.types.differential_privacy_template_parameters_input


class PrivacyBudgetTemplateParametersInputDifferentialPrivacyMember(
    TypedDict, closed=True
):
    differentialPrivacy: "capo_cleanrooms.types.differential_privacy_template_parameters_input.DifferentialPrivacyTemplateParametersInput"


class PrivacyBudgetTemplateParametersInputAccessBudgetMember(TypedDict, closed=True):
    accessBudget: "capo_cleanrooms.types.access_budgets_privacy_template_parameters_input.AccessBudgetsPrivacyTemplateParametersInput"


PrivacyBudgetTemplateParametersInput: TypeAlias = (
    PrivacyBudgetTemplateParametersInputDifferentialPrivacyMember
    | PrivacyBudgetTemplateParametersInputAccessBudgetMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PrivacyBudgetTemplateParametersInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrivacyBudgetTemplateParametersInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "differentialPrivacy" in value:
        import capo_cleanrooms.types.differential_privacy_template_parameters_input

        return {
            "differentialPrivacy": capo_cleanrooms.types.differential_privacy_template_parameters_input._serialize_json(
                value["differentialPrivacy"]
            )
        }
    elif "accessBudget" in value:
        import capo_cleanrooms.types.access_budgets_privacy_template_parameters_input

        return {
            "accessBudget": capo_cleanrooms.types.access_budgets_privacy_template_parameters_input._serialize_json(
                value["accessBudget"]
            )
        }
    else:
        raise SerializationError(
            "PrivacyBudgetTemplateParametersInput: no variant present"
        )
