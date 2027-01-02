"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetCollaborationPrivacyBudgetTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_privacy_budget_template


class GetCollaborationPrivacyBudgetTemplateOutput(TypedDict, closed=True):
    collaboration_privacy_budget_template: "capo_cleanrooms.types.collaboration_privacy_budget_template.CollaborationPrivacyBudgetTemplate"
    """<p>Returns the details of the privacy budget template that you requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCollaborationPrivacyBudgetTemplateOutput:
    out: GetCollaborationPrivacyBudgetTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("collaborationPrivacyBudgetTemplate") is not None:
        import capo_cleanrooms.types.collaboration_privacy_budget_template

        out["collaboration_privacy_budget_template"] = (
            capo_cleanrooms.types.collaboration_privacy_budget_template._deserialize_json(
                data["collaborationPrivacyBudgetTemplate"]
            )
        )
    else:
        raise DeserializationError(
            "GetCollaborationPrivacyBudgetTemplateOutput.collaboration_privacy_budget_template required"
        )
    return out
