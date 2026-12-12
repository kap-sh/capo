"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanOffering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.currency_code
    import capo_sagemaker.types.reserved_capacity_offerings
    import capo_sagemaker.types.sage_maker_resource_names
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_plan_duration_hours
    import capo_sagemaker.types.training_plan_duration_minutes
    import capo_sagemaker.types.training_plan_offering_id


class TrainingPlanOffering(TypedDict, closed=True):
    training_plan_offering_id: NotRequired[
        "capo_sagemaker.types.training_plan_offering_id.TrainingPlanOfferingId"
    ]
    """<p>The unique identifier for this training plan offering.</p>"""
    target_resources: NotRequired[
        "capo_sagemaker.types.sage_maker_resource_names.SageMakerResourceNames"
    ]
    """<p>The target resources (e.g., SageMaker Training Jobs, SageMaker HyperPod, SageMaker Endpoints, Studio apps) for this training plan offering.</p> <p>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html">UpdateTrainingPlan</a>.</p> <ul> <li> <p>SageMaker training jobs use the capacity to schedule and run training jobs.</p> </li> <li> <p>HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.</p> </li> <li> <p>SageMaker endpoints use the capacity to provide compute resources for model deployment.</p> </li> <li> <p>Studio apps use the capacity to launch JupyterLab and Code Editor apps.</p> </li> </ul>"""
    eligible_resources: NotRequired[
        "capo_sagemaker.types.sage_maker_resource_names.SageMakerResourceNames"
    ]
    """<p>The target resources that a training plan bought from this offering can be associated with by using <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html">UpdateTrainingPlan</a>, in addition to the offering's target resource.</p>"""
    requested_start_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The requested start time that the user specified when searching for the training plan offering.</p>"""
    requested_end_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The requested end time that the user specified when searching for the training plan offering.</p>"""
    duration_hours: NotRequired[
        "capo_sagemaker.types.training_plan_duration_hours.TrainingPlanDurationHours"
    ]
    """<p>The number of whole hours in the total duration for this training plan offering.</p>"""
    duration_minutes: NotRequired[
        "capo_sagemaker.types.training_plan_duration_minutes.TrainingPlanDurationMinutes"
    ]
    """<p>The additional minutes beyond whole hours in the total duration for this training plan offering.</p>"""
    upfront_fee: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The upfront fee for this training plan offering.</p>"""
    currency_code: NotRequired["capo_sagemaker.types.currency_code.CurrencyCode"]
    """<p>The currency code for the upfront fee (e.g., USD).</p>"""
    reserved_capacity_offerings: NotRequired[
        "capo_sagemaker.types.reserved_capacity_offerings.ReservedCapacityOfferings"
    ]
    """<p>A list of reserved capacity offerings associated with this training plan offering.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: TrainingPlanOffering) -> dict:
    out: dict = {}
    if "training_plan_offering_id" in value:
        out["TrainingPlanOfferingId"] = value["training_plan_offering_id"]
    if "target_resources" in value:
        import capo_sagemaker.types.sage_maker_resource_names

        out["TargetResources"] = (
            capo_sagemaker.types.sage_maker_resource_names.serialize_aws_json_1_1(
                value["target_resources"]
            )
        )
    if "eligible_resources" in value:
        import capo_sagemaker.types.sage_maker_resource_names

        out["EligibleResources"] = (
            capo_sagemaker.types.sage_maker_resource_names.serialize_aws_json_1_1(
                value["eligible_resources"]
            )
        )
    if "requested_start_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["RequestedStartTimeAfter"] = (
            capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
                value["requested_start_time_after"]
            )
        )
    if "requested_end_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["RequestedEndTimeBefore"] = (
            capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
                value["requested_end_time_before"]
            )
        )
    if "duration_hours" in value:
        out["DurationHours"] = value["duration_hours"]
    if "duration_minutes" in value:
        out["DurationMinutes"] = value["duration_minutes"]
    if "upfront_fee" in value:
        out["UpfrontFee"] = value["upfront_fee"]
    if "currency_code" in value:
        out["CurrencyCode"] = value["currency_code"]
    if "reserved_capacity_offerings" in value:
        import capo_sagemaker.types.reserved_capacity_offerings

        out["ReservedCapacityOfferings"] = (
            capo_sagemaker.types.reserved_capacity_offerings.serialize_aws_json_1_1(
                value["reserved_capacity_offerings"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> TrainingPlanOffering:
    out: TrainingPlanOffering = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanOfferingId") is not None:
        out["training_plan_offering_id"] = data["TrainingPlanOfferingId"]
    if data.get("TargetResources") is not None:
        import capo_sagemaker.types.sage_maker_resource_names

        out["target_resources"] = (
            capo_sagemaker.types.sage_maker_resource_names.deserialize_aws_json_1_1(
                data["TargetResources"]
            )
        )
    if data.get("EligibleResources") is not None:
        import capo_sagemaker.types.sage_maker_resource_names

        out["eligible_resources"] = (
            capo_sagemaker.types.sage_maker_resource_names.deserialize_aws_json_1_1(
                data["EligibleResources"]
            )
        )
    if data.get("RequestedStartTimeAfter") is not None:
        import capo_sagemaker.types.timestamp

        out["requested_start_time_after"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["RequestedStartTimeAfter"]
            )
        )
    if data.get("RequestedEndTimeBefore") is not None:
        import capo_sagemaker.types.timestamp

        out["requested_end_time_before"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["RequestedEndTimeBefore"]
            )
        )
    if data.get("DurationHours") is not None:
        out["duration_hours"] = data["DurationHours"]
    if data.get("DurationMinutes") is not None:
        out["duration_minutes"] = data["DurationMinutes"]
    if data.get("UpfrontFee") is not None:
        out["upfront_fee"] = data["UpfrontFee"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("ReservedCapacityOfferings") is not None:
        import capo_sagemaker.types.reserved_capacity_offerings

        out["reserved_capacity_offerings"] = (
            capo_sagemaker.types.reserved_capacity_offerings.deserialize_aws_json_1_1(
                data["ReservedCapacityOfferings"]
            )
        )
    return out
