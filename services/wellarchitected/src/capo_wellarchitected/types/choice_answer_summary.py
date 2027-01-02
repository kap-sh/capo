"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceAnswerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_id
    import capo_wellarchitected.types.choice_reason
    import capo_wellarchitected.types.choice_status


class ChoiceAnswerSummary(TypedDict, closed=True):
    choice_id: NotRequired["capo_wellarchitected.types.choice_id.ChoiceId"]
    status: NotRequired["capo_wellarchitected.types.choice_status.ChoiceStatus"]
    """<p>The status of a choice.</p>"""
    reason: NotRequired["capo_wellarchitected.types.choice_reason.ChoiceReason"]
    """<p>The reason why a choice is non-applicable to a question in your workload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChoiceAnswerSummary:
    out: ChoiceAnswerSummary = {}  # type: ignore[typeddict-item]
    if data.get("ChoiceId") is not None:
        out["choice_id"] = data["ChoiceId"]
    if data.get("Status") is not None:
        import capo_wellarchitected.types.choice_status

        out["status"] = capo_wellarchitected.types.choice_status._deserialize_json(
            data["Status"]
        )
    if data.get("Reason") is not None:
        import capo_wellarchitected.types.choice_reason

        out["reason"] = capo_wellarchitected.types.choice_reason._deserialize_json(
            data["Reason"]
        )
    return out
