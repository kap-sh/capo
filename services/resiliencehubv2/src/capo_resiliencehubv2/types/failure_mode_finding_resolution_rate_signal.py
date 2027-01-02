"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeFindingResolutionRateSignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.signal_days
    import capo_resiliencehubv2.types.signal_weight


class FailureModeFindingResolutionRateSignal(TypedDict, closed=True):
    status: NotRequired["capo_resiliencehubv2.types.enablement_status.EnablementStatus"]
    """<p>The enablement status of the signal.</p>"""
    weight: NotRequired["capo_resiliencehubv2.types.signal_weight.SignalWeight"]
    """<p>The weight of the signal in the resilience score.</p>"""
    resolution_target_days: NotRequired[
        "capo_resiliencehubv2.types.signal_days.SignalDays"
    ]
    """<p>The target average number of days to resolve a finding, from 1 to 90.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FailureModeFindingResolutionRateSignal) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._serialize_json(
            value["status"]
        )
    if "weight" in value:
        out["weight"] = value["weight"]
    if "resolution_target_days" in value:
        out["resolutionTargetDays"] = value["resolution_target_days"]
    return out


def _deserialize_json(data: dict) -> FailureModeFindingResolutionRateSignal:
    out: FailureModeFindingResolutionRateSignal = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._deserialize_json(
            data["status"]
        )
    if data.get("weight") is not None:
        out["weight"] = data["weight"]
    if data.get("resolutionTargetDays") is not None:
        out["resolution_target_days"] = data["resolutionTargetDays"]
    return out
