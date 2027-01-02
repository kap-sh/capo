"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeFindingSeveritySignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.enablement_status
    import capo_resiliencehubv2.types.signal_weight


class FailureModeFindingSeveritySignal(TypedDict, closed=True):
    status: NotRequired["capo_resiliencehubv2.types.enablement_status.EnablementStatus"]
    """<p>The enablement status of the signal.</p>"""
    weight: NotRequired["capo_resiliencehubv2.types.signal_weight.SignalWeight"]
    """<p>The weight of the signal in the resilience score.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FailureModeFindingSeveritySignal) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._serialize_json(
            value["status"]
        )
    if "weight" in value:
        out["weight"] = value["weight"]
    return out


def _deserialize_json(data: dict) -> FailureModeFindingSeveritySignal:
    out: FailureModeFindingSeveritySignal = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.enablement_status

        out["status"] = capo_resiliencehubv2.types.enablement_status._deserialize_json(
            data["status"]
        )
    if data.get("weight") is not None:
        out["weight"] = data["weight"]
    return out
