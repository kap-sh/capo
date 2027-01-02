"""Generated from Smithy shape ``com.amazonaws.ecs#BaselineEbsBandwidthMbpsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer


class BaselineEbsBandwidthMbpsRequest(TypedDict, closed=True):
    min: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The minimum baseline Amazon EBS bandwidth in Mbps. Instance types with lower Amazon EBS bandwidth are excluded from selection.</p>"""
    max: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The maximum baseline Amazon EBS bandwidth in Mbps. Instance types with higher Amazon EBS bandwidth are excluded from selection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BaselineEbsBandwidthMbpsRequest) -> dict:
    out: dict = {}
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> BaselineEbsBandwidthMbpsRequest:
    out: BaselineEbsBandwidthMbpsRequest = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    return out
