"""Generated from Smithy shape ``com.amazonaws.acm#ThrottlingReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.coral_availability_throttled_resource
    import capo_acm.types.coral_availability_throttling_reason


class ThrottlingReason(TypedDict, closed=True):
    reason: NotRequired[
        "capo_acm.types.coral_availability_throttling_reason.CoralAvailabilityThrottlingReason"
    ]
    """<p>A description of why a request was throttled.</p>"""
    resource: NotRequired[
        "capo_acm.types.coral_availability_throttled_resource.CoralAvailabilityThrottledResource"
    ]
    """<p>The resource that causes the request to be throttled.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ThrottlingReason:
    out: ThrottlingReason = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    return out
