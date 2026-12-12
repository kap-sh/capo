"""Generated from Smithy shape ``com.amazonaws.sagemaker#SearchTrainingPlanOfferingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.reserved_capacity_instance_count
    import capo_sagemaker.types.reserved_capacity_instance_type
    import capo_sagemaker.types.sage_maker_resource_names
    import capo_sagemaker.types.string
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_plan_duration_hours_input
    import capo_sagemaker.types.ultra_server_count
    import capo_sagemaker.types.ultra_server_type


class SearchTrainingPlanOfferingsRequest(TypedDict, closed=True):
    instance_type: NotRequired[
        "capo_sagemaker.types.reserved_capacity_instance_type.ReservedCapacityInstanceType"
    ]
    """<p>The type of instance you want to search for in the available training plan offerings. This field allows you to filter the search results based on the specific compute resources you require for your SageMaker training jobs or SageMaker HyperPod clusters. When searching for training plan offerings, specifying the instance type helps you find Reserved Instances that match your computational needs.</p>"""
    instance_count: NotRequired[
        "capo_sagemaker.types.reserved_capacity_instance_count.ReservedCapacityInstanceCount"
    ]
    """<p>The number of instances you want to reserve in the training plan offerings. This allows you to specify the quantity of compute resources needed for your SageMaker training jobs or SageMaker HyperPod clusters, helping you find reserved capacity offerings that match your requirements.</p>"""
    ultra_server_type: NotRequired[
        "capo_sagemaker.types.ultra_server_type.UltraServerType"
    ]
    """<p>The type of UltraServer to search for, such as ml.u-p6e-gb200x72.</p>"""
    ultra_server_count: NotRequired[
        "capo_sagemaker.types.ultra_server_count.UltraServerCount"
    ]
    """<p>The number of UltraServers to search for.</p>"""
    start_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter to search for training plan offerings with a start time after a specified date.</p>"""
    end_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter to search for reserved capacity offerings with an end time before a specified date.</p>"""
    duration_hours: NotRequired[
        "capo_sagemaker.types.training_plan_duration_hours_input.TrainingPlanDurationHoursInput"
    ]
    """<p>The desired duration in hours for the training plan offerings.</p>"""
    target_resources: NotRequired[
        "capo_sagemaker.types.sage_maker_resource_names.SageMakerResourceNames"
    ]
    """<p>The target resources (e.g., SageMaker Training Jobs, SageMaker HyperPod, SageMaker Endpoints, Studio apps) to search for in the offerings.</p> <p>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html">UpdateTrainingPlan</a>.</p> <ul> <li> <p>SageMaker training jobs use the capacity to schedule and run training jobs.</p> </li> <li> <p>HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.</p> </li> <li> <p>SageMaker endpoints use the capacity to provide compute resources for model deployment.</p> </li> <li> <p>Studio apps use the capacity to launch JupyterLab and Code Editor apps.</p> </li> </ul> <p>SageMaker searches for offerings for the first target resource in the list. Each offering's <code>EligibleResources</code> lists the target resources that you can associate with a plan bought from that offering.</p>"""
    training_plan_arn: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The Amazon Resource Name (ARN); of an existing training plan to search for extension offerings. When specified, the API returns extension offerings that can be used to extend the specified training plan.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SearchTrainingPlanOfferingsRequest) -> dict:
    out: dict = {}
    if "instance_type" in value:
        import capo_sagemaker.types.reserved_capacity_instance_type

        out["InstanceType"] = (
            capo_sagemaker.types.reserved_capacity_instance_type.serialize_aws_json_1_1(
                value["instance_type"]
            )
        )
    if "instance_count" in value:
        out["InstanceCount"] = value["instance_count"]
    if "ultra_server_type" in value:
        out["UltraServerType"] = value["ultra_server_type"]
    if "ultra_server_count" in value:
        out["UltraServerCount"] = value["ultra_server_count"]
    if "start_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["StartTimeAfter"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["start_time_after"]
        )
    if "end_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["EndTimeBefore"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["end_time_before"]
        )
    if "duration_hours" in value:
        out["DurationHours"] = value["duration_hours"]
    if "target_resources" in value:
        import capo_sagemaker.types.sage_maker_resource_names

        out["TargetResources"] = (
            capo_sagemaker.types.sage_maker_resource_names.serialize_aws_json_1_1(
                value["target_resources"]
            )
        )
    if "training_plan_arn" in value:
        out["TrainingPlanArn"] = value["training_plan_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SearchTrainingPlanOfferingsRequest:
    out: SearchTrainingPlanOfferingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.reserved_capacity_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.reserved_capacity_instance_type.deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("InstanceCount") is not None:
        out["instance_count"] = data["InstanceCount"]
    if data.get("UltraServerType") is not None:
        out["ultra_server_type"] = data["UltraServerType"]
    if data.get("UltraServerCount") is not None:
        out["ultra_server_count"] = data["UltraServerCount"]
    if data.get("StartTimeAfter") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time_after"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["StartTimeAfter"]
            )
        )
    if data.get("EndTimeBefore") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time_before"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["EndTimeBefore"]
            )
        )
    if data.get("DurationHours") is not None:
        out["duration_hours"] = data["DurationHours"]
    if data.get("TargetResources") is not None:
        import capo_sagemaker.types.sage_maker_resource_names

        out["target_resources"] = (
            capo_sagemaker.types.sage_maker_resource_names.deserialize_aws_json_1_1(
                data["TargetResources"]
            )
        )
    if data.get("TrainingPlanArn") is not None:
        out["training_plan_arn"] = data["TrainingPlanArn"]
    return out
