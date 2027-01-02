"""Generated from Smithy shape ``com.amazonaws.sagemaker#PutModelPackageGroupPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_group_arn


class PutModelPackageGroupPolicyOutput(TypedDict, closed=True):
    model_package_group_arn: NotRequired[
        "capo_sagemaker.types.model_package_group_arn.ModelPackageGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model package group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutModelPackageGroupPolicyOutput:
    out: PutModelPackageGroupPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("ModelPackageGroupArn") is not None:
        out["model_package_group_arn"] = data["ModelPackageGroupArn"]
    return out
