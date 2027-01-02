"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateComputeQuotaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.compute_quota_arn
    import capo_sagemaker.types.integer


class UpdateComputeQuotaResponse(TypedDict, closed=True):
    compute_quota_arn: NotRequired[
        "capo_sagemaker.types.compute_quota_arn.ComputeQuotaArn"
    ]
    """<p>ARN of the compute allocation definition.</p>"""
    compute_quota_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>Version of the compute allocation definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateComputeQuotaResponse:
    out: UpdateComputeQuotaResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComputeQuotaArn") is not None:
        out["compute_quota_arn"] = data["ComputeQuotaArn"]
    if data.get("ComputeQuotaVersion") is not None:
        out["compute_quota_version"] = data["ComputeQuotaVersion"]
    return out
