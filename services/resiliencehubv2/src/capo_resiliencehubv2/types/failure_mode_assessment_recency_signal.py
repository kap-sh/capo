"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeAssessmentRecencySignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.signal_days
    import capo_resiliencehubv2.types.signal_weight


class FailureModeAssessmentRecencySignal(TypedDict, closed=True):
    status: NotRequired["capo_resiliencehubv2.types.enablement_status.EnablementStatus"]
    """<p>The enablement status of the signal.</p>"""
    weight: NotRequired["capo_resiliencehubv2.types.signal_weight.SignalWeight"]
    """<p>The weight of the signal in the resilience score.</p>"""
    staleness_threshold_days: NotRequired[
        "capo_resiliencehubv2.types.signal_days.SignalDays"
    ]
    """<p>The number of days after which the latest assessment counts as stale, from 1 to 90.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FailureModeAssessmentRecencySignal) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._serialize_json(
            value["status"]
        )
    if "weight" in value:
        out["weight"] = value["weight"]
    if "staleness_threshold_days" in value:
        out["stalenessThresholdDays"] = value["staleness_threshold_days"]
    return out


def _deserialize_json(data: dict) -> FailureModeAssessmentRecencySignal:
    out: FailureModeAssessmentRecencySignal = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._deserialize_json(
            data["status"]
        )
    if data.get("weight") is not None:
        out["weight"] = data["weight"]
    if data.get("stalenessThresholdDays") is not None:
        out["staleness_threshold_days"] = data["stalenessThresholdDays"]
    return out
