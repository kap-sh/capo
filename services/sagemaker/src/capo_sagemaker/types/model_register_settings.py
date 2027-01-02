"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelRegisterSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_status
    import capo_sagemaker.types.role_arn


class ModelRegisterSettings(TypedDict, closed=True):
    status: NotRequired["capo_sagemaker.types.feature_status.FeatureStatus"]
    """<p>Describes whether the integration to the model registry is enabled or disabled in the Canvas application.</p>"""
    cross_account_model_register_role_arn: NotRequired[
        "capo_sagemaker.types.role_arn.RoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker model registry account. Required only to register model versions created by a different SageMaker Canvas Amazon Web Services account than the Amazon Web Services account in which SageMaker model registry is set up.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelRegisterSettings) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.feature_status

        out["Status"] = capo_sagemaker.types.feature_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "cross_account_model_register_role_arn" in value:
        out["CrossAccountModelRegisterRoleArn"] = value[
            "cross_account_model_register_role_arn"
        ]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelRegisterSettings:
    out: ModelRegisterSettings = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.feature_status

        out["status"] = capo_sagemaker.types.feature_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CrossAccountModelRegisterRoleArn") is not None:
        out["cross_account_model_register_role_arn"] = data[
            "CrossAccountModelRegisterRoleArn"
        ]
    return out
