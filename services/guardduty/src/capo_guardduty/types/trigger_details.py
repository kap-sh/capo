"""Generated from Smithy shape ``com.amazonaws.guardduty#TriggerDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.non_empty_string
    import capo_guardduty.types.trigger_type


class TriggerDetails(TypedDict, closed=True):
    guard_duty_finding_id: NotRequired[
        "capo_guardduty.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ID of the GuardDuty finding that triggered the malware scan.</p>"""
    description: NotRequired["capo_guardduty.types.non_empty_string.NonEmptyString"]
    """<p>The description of the scan trigger.</p>"""
    trigger_type: NotRequired["capo_guardduty.types.trigger_type.TriggerType"]
    """<p>Specifies the trigger type that started the malware scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TriggerDetails:
    out: TriggerDetails = {}  # type: ignore[typeddict-item]
    if data.get("guardDutyFindingId") is not None:
        out["guard_duty_finding_id"] = data["guardDutyFindingId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("triggerType") is not None:
        import capo_guardduty.types.trigger_type

        out["trigger_type"] = capo_guardduty.types.trigger_type._deserialize_json(
            data["triggerType"]
        )
    return out
