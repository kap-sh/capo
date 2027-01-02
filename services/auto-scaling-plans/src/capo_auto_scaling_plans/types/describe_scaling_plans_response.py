"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#DescribeScalingPlansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.next_token
    import capo_auto_scaling_plans.types.scaling_plans


class DescribeScalingPlansResponse(TypedDict, closed=True):
    scaling_plans: NotRequired[
        "capo_auto_scaling_plans.types.scaling_plans.ScalingPlans"
    ]
    """<p>Information about the scaling plans.</p>"""
    next_token: NotRequired["capo_auto_scaling_plans.types.next_token.NextToken"]
    """<p>The token required to get the next set of results. This value is <code>null</code> if there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeScalingPlansResponse:
    out: DescribeScalingPlansResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScalingPlans") is not None:
        import capo_auto_scaling_plans.types.scaling_plans

        out["scaling_plans"] = (
            capo_auto_scaling_plans.types.scaling_plans._deserialize_aws_json_1_1(
                data["ScalingPlans"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
