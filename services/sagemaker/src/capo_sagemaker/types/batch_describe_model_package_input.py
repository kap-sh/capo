"""Generated from Smithy shape ``com.amazonaws.sagemaker#BatchDescribeModelPackageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_arn_list


class BatchDescribeModelPackageInput(TypedDict, closed=True):
    model_package_arn_list: NotRequired[
        "capo_sagemaker.types.model_package_arn_list.ModelPackageArnList"
    ]
    """<p>The list of Amazon Resource Name (ARN) of the model package groups.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDescribeModelPackageInput) -> dict:
    out: dict = {}
    if "model_package_arn_list" in value:
        import capo_sagemaker.types.model_package_arn_list

        out["ModelPackageArnList"] = (
            capo_sagemaker.types.model_package_arn_list._serialize_aws_json_1_1(
                value["model_package_arn_list"]
            )
        )
    return out
