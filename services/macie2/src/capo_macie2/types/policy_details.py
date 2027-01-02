"""Generated from Smithy shape ``com.amazonaws.macie2#PolicyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.finding_action
    import capo_macie2.types.finding_actor


class PolicyDetails(TypedDict, closed=True):
    action: NotRequired["capo_macie2.types.finding_action.FindingAction"]
    """<p>The action that produced the finding.</p>"""
    actor: NotRequired["capo_macie2.types.finding_actor.FindingActor"]
    """<p>The entity that performed the action that produced the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyDetails:
    out: PolicyDetails = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_macie2.types.finding_action

        out["action"] = capo_macie2.types.finding_action._deserialize_json(
            data["action"]
        )
    if data.get("actor") is not None:
        import capo_macie2.types.finding_actor

        out["actor"] = capo_macie2.types.finding_actor._deserialize_json(data["actor"])
    return out
