"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateTrainingPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_associations
    import capo_sagemaker.types.sage_maker_resource_names
    import capo_sagemaker.types.training_plan_arn
    import capo_sagemaker.types.training_plan_status


class UpdateTrainingPlanResponse(TypedDict, closed=True):
    training_plan_arn: NotRequired[
        "capo_sagemaker.types.training_plan_arn.TrainingPlanArn"
    ]
    """<p>The Amazon Resource Name (ARN); of the updated training plan.</p>"""
    status: NotRequired["capo_sagemaker.types.training_plan_status.TrainingPlanStatus"]
    """<p>The current status of the training plan.</p>"""
    target_resources: NotRequired[
        "capo_sagemaker.types.sage_maker_resource_names.SageMakerResourceNames"
    ]
    """<p>The target resources that can use the training plan now. The first value is the target resource that the plan was bought for. A target resource that you just added appears here once it can use the plan's capacity.</p>"""
    resource_associations: NotRequired[
        "capo_sagemaker.types.resource_associations.ResourceAssociations"
    ]
    """<p>The target resources associated with the training plan and the status of each association.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateTrainingPlanResponse) -> dict:
    out: dict = {}
    if "training_plan_arn" in value:
        out["TrainingPlanArn"] = value["training_plan_arn"]
    if "status" in value:
        import capo_sagemaker.types.training_plan_status

        out["Status"] = (
            capo_sagemaker.types.training_plan_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "target_resources" in value:
        import capo_sagemaker.types.sage_maker_resource_names

        out["TargetResources"] = (
            capo_sagemaker.types.sage_maker_resource_names.serialize_aws_json_1_1(
                value["target_resources"]
            )
        )
    if "resource_associations" in value:
        import capo_sagemaker.types.resource_associations

        out["ResourceAssociations"] = (
            capo_sagemaker.types.resource_associations.serialize_aws_json_1_1(
                value["resource_associations"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateTrainingPlanResponse:
    out: UpdateTrainingPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanArn") is not None:
        out["training_plan_arn"] = data["TrainingPlanArn"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.training_plan_status

        out["status"] = (
            capo_sagemaker.types.training_plan_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("TargetResources") is not None:
        import capo_sagemaker.types.sage_maker_resource_names

        out["target_resources"] = (
            capo_sagemaker.types.sage_maker_resource_names.deserialize_aws_json_1_1(
                data["TargetResources"]
            )
        )
    if data.get("ResourceAssociations") is not None:
        import capo_sagemaker.types.resource_associations

        out["resource_associations"] = (
            capo_sagemaker.types.resource_associations.deserialize_aws_json_1_1(
                data["ResourceAssociations"]
            )
        )
    return out
