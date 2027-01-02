"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeEdgePackagingJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name


class DescribeEdgePackagingJobRequest(TypedDict, closed=True):
    edge_packaging_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the edge packaging job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeEdgePackagingJobRequest) -> dict:
    out: dict = {}
    if "edge_packaging_job_name" in value:
        out["EdgePackagingJobName"] = value["edge_packaging_job_name"]
    return out
