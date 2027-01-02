"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantCapacityReservationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_preference
    import capo_sagemaker.types.ec2_capacity_reservations_list
    import capo_sagemaker.types.ml_reservation_arn
    import capo_sagemaker.types.task_count


class ProductionVariantCapacityReservationSummary(TypedDict, closed=True):
    ml_reservation_arn: NotRequired[
        "capo_sagemaker.types.ml_reservation_arn.MlReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the ML capacity reservation that SageMaker AI applies when it deploys the endpoint.</p>"""
    capacity_reservation_preference: NotRequired[
        "capo_sagemaker.types.capacity_reservation_preference.CapacityReservationPreference"
    ]
    """<p>The option that you chose for the capacity reservation. SageMaker AI supports the following options:</p> <dl> <dt>capacity-reservations-only</dt> <dd> <p>SageMaker AI launches instances only into an ML capacity reservation. If no capacity is available, the instances fail to launch.</p> </dd> </dl>"""
    total_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances that you allocated to the ML capacity reservation.</p>"""
    available_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances that are currently available in the ML capacity reservation.</p>"""
    used_by_current_endpoint: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances from the ML capacity reservation that are being used by the endpoint.</p>"""
    ec2_capacity_reservations: NotRequired[
        "capo_sagemaker.types.ec2_capacity_reservations_list.Ec2CapacityReservationsList"
    ]
    """<p>The EC2 capacity reservations that are shared to this ML capacity reservation, if any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ProductionVariantCapacityReservationSummary:
    out: ProductionVariantCapacityReservationSummary = {}  # type: ignore[typeddict-item]
    if data.get("MlReservationArn") is not None:
        out["ml_reservation_arn"] = data["MlReservationArn"]
    if data.get("CapacityReservationPreference") is not None:
        import capo_sagemaker.types.capacity_reservation_preference

        out["capacity_reservation_preference"] = (
            capo_sagemaker.types.capacity_reservation_preference._deserialize_aws_json_1_1(
                data["CapacityReservationPreference"]
            )
        )
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("AvailableInstanceCount") is not None:
        out["available_instance_count"] = data["AvailableInstanceCount"]
    if data.get("UsedByCurrentEndpoint") is not None:
        out["used_by_current_endpoint"] = data["UsedByCurrentEndpoint"]
    if data.get("Ec2CapacityReservations") is not None:
        import capo_sagemaker.types.ec2_capacity_reservations_list

        out["ec2_capacity_reservations"] = (
            capo_sagemaker.types.ec2_capacity_reservations_list._deserialize_aws_json_1_1(
                data["Ec2CapacityReservations"]
            )
        )
    return out
