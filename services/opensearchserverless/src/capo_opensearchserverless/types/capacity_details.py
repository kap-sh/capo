"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CapacityDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.autoscaling_status


class CapacityDetails(TypedDict, closed=True):
    capacity_in_ocu: NotRequired["float"]
    """<p>The current capacity in OpenSearch Compute Units (OCUs).</p>"""
    autoscaling_status: NotRequired[
        "capo_opensearchserverless.types.autoscaling_status.AutoscalingStatus"
    ]
    """<p>The current autoscaling status for the collection group.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CapacityDetails:
    out: CapacityDetails = {}  # type: ignore[typeddict-item]
    if data.get("capacityInOcu") is not None:
        out["capacity_in_ocu"] = float(data["capacityInOcu"])
    if data.get("autoscalingStatus") is not None:
        out["autoscaling_status"] = data["autoscalingStatus"]
    return out
