"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeModelPackageGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.managed_configuration
    import capo_sagemaker.types.model_package_group_arn
    import capo_sagemaker.types.model_package_group_status
    import capo_sagemaker.types.user_context


class DescribeModelPackageGroupOutput(TypedDict, closed=True):
    model_package_group_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model group.</p>"""
    model_package_group_arn: NotRequired[
        "capo_sagemaker.types.model_package_group_arn.ModelPackageGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model group.</p>"""
    model_package_group_description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>A description of the model group.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The time that the model group was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    model_package_group_status: NotRequired[
        "capo_sagemaker.types.model_package_group_status.ModelPackageGroupStatus"
    ]
    """<p>The status of the model group.</p>"""
    managed_configuration: NotRequired[
        "capo_sagemaker.types.managed_configuration.ManagedConfiguration"
    ]
    """<p>The managed configuration of the model package group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeModelPackageGroupOutput:
    out: DescribeModelPackageGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("ModelPackageGroupName") is not None:
        out["model_package_group_name"] = data["ModelPackageGroupName"]
    if data.get("ModelPackageGroupArn") is not None:
        out["model_package_group_arn"] = data["ModelPackageGroupArn"]
    if data.get("ModelPackageGroupDescription") is not None:
        out["model_package_group_description"] = data["ModelPackageGroupDescription"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("ModelPackageGroupStatus") is not None:
        import capo_sagemaker.types.model_package_group_status

        out["model_package_group_status"] = (
            capo_sagemaker.types.model_package_group_status._deserialize_aws_json_1_1(
                data["ModelPackageGroupStatus"]
            )
        )
    if data.get("ManagedConfiguration") is not None:
        import capo_sagemaker.types.managed_configuration

        out["managed_configuration"] = (
            capo_sagemaker.types.managed_configuration._deserialize_aws_json_1_1(
                data["ManagedConfiguration"]
            )
        )
    return out
