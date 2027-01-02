"""Generated from Smithy shape ``com.amazonaws.emr#DescribeStepInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_id
    import capo_emr.types.step_id


class DescribeStepInput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The identifier of the cluster with steps to describe.</p>"""
    step_id: NotRequired["capo_emr.types.step_id.StepId"]
    """<p>The identifier of the step to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeStepInput) -> dict:
    out: dict = {}
    if "cluster_id" in value:
        out["ClusterId"] = value["cluster_id"]
    if "step_id" in value:
        out["StepId"] = value["step_id"]
    return out
