"""Generated from Smithy shape ``com.amazonaws.polly#ThrottlingReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.coral_availability_throttled_resource
    import capo_polly.types.coral_availability_throttling_reason


class ThrottlingReason(TypedDict, closed=True):
    reason: NotRequired[
        "capo_polly.types.coral_availability_throttling_reason.CoralAvailabilityThrottlingReason"
    ]
    """<p>The reason code explaining why the request was throttled.</p>"""
    resource: NotRequired[
        "capo_polly.types.coral_availability_throttled_resource.CoralAvailabilityThrottledResource"
    ]
    """<p>The resource that caused the throttling.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThrottlingReason:
    out: ThrottlingReason = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    return out
