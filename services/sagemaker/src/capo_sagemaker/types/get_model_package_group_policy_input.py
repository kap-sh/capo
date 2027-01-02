"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetModelPackageGroupPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name


class GetModelPackageGroupPolicyInput(TypedDict, closed=True):
    model_package_group_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model group for which to get the resource policy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetModelPackageGroupPolicyInput) -> dict:
    out: dict = {}
    if "model_package_group_name" in value:
        out["ModelPackageGroupName"] = value["model_package_group_name"]
    return out
