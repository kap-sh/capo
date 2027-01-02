"""Generated from Smithy shape ``com.amazonaws.pinpointemail#PutDedicatedIpWarmupAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.ip
    import capo_pinpoint_email.types.percentage100_wrapper


class PutDedicatedIpWarmupAttributesRequest(TypedDict, closed=True):
    ip: "capo_pinpoint_email.types.ip.Ip"
    """<p>The dedicated IP address that you want to update the warm-up attributes for.</p>"""
    warmup_percentage: (
        "capo_pinpoint_email.types.percentage100_wrapper.Percentage100Wrapper"
    )
    """<p>The warm-up percentage that you want to associate with the dedicated IP address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutDedicatedIpWarmupAttributesRequest) -> dict:
    out: dict = {}
    out["WarmupPercentage"] = value["warmup_percentage"]
    return out
