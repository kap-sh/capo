"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdatePrivacyBudgetTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.privacy_budget_template


class UpdatePrivacyBudgetTemplateOutput(TypedDict, closed=True):
    privacy_budget_template: (
        "capo_cleanrooms.types.privacy_budget_template.PrivacyBudgetTemplate"
    )
    """<p>Summary of the privacy budget template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePrivacyBudgetTemplateOutput:
    out: UpdatePrivacyBudgetTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("privacyBudgetTemplate") is not None:
        import capo_cleanrooms.types.privacy_budget_template

        out["privacy_budget_template"] = (
            capo_cleanrooms.types.privacy_budget_template._deserialize_json(
                data["privacyBudgetTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "UpdatePrivacyBudgetTemplateOutput.privacy_budget_template required"
        )
    return out
