"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateModelPackageOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_arn


class CreateModelPackageOutput(TypedDict, closed=True):
    model_package_arn: NotRequired[
        "capo_sagemaker.types.model_package_arn.ModelPackageArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the new model package.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateModelPackageOutput:
    out: CreateModelPackageOutput = {}  # type: ignore[typeddict-item]
    if data.get("ModelPackageArn") is not None:
        out["model_package_arn"] = data["ModelPackageArn"]
    return out
