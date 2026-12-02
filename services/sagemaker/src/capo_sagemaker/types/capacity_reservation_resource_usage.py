"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationResourceUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_resource_type
    import capo_sagemaker.types.in_use_instance_count


class CapacityReservationResourceUsage(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_sagemaker.types.capacity_reservation_resource_type.CapacityReservationResourceType"
    ]
    """<p>The type of resource that uses the instances. Valid values:</p> <dl> <dt>HyperPodClusters</dt> <dd> <p>SageMaker AI HyperPod clusters.</p> </dd> <dt>Endpoints</dt> <dd> <p>SageMaker AI endpoints.</p> </dd> </dl>"""
    in_use_instance_count: NotRequired[
        "capo_sagemaker.types.in_use_instance_count.InUseInstanceCount"
    ]
    """<p>The number of instances from the SageMaker Capacity Reservation that are in use.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationResourceUsage) -> dict:
    out: dict = {}
    if "resource_type" in value:
        import capo_sagemaker.types.capacity_reservation_resource_type

        out["ResourceType"] = (
            capo_sagemaker.types.capacity_reservation_resource_type.serialize_aws_json_1_1(
                value["resource_type"]
            )
        )
    if "in_use_instance_count" in value:
        out["InUseInstanceCount"] = value["in_use_instance_count"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CapacityReservationResourceUsage:
    out: CapacityReservationResourceUsage = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_sagemaker.types.capacity_reservation_resource_type

        out["resource_type"] = (
            capo_sagemaker.types.capacity_reservation_resource_type.deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("InUseInstanceCount") is not None:
        out["in_use_instance_count"] = data["InUseInstanceCount"]
    return out
