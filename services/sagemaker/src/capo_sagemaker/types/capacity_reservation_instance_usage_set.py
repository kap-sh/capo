"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationInstanceUsageSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_instance_usage

CapacityReservationInstanceUsageSet: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_instance_usage.CapacityReservationInstanceUsage"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationInstanceUsageSet) -> list:
    import capo_sagemaker.types.capacity_reservation_instance_usage

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.capacity_reservation_instance_usage.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> CapacityReservationInstanceUsageSet:
    import capo_sagemaker.types.capacity_reservation_instance_usage

    out: CapacityReservationInstanceUsageSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.capacity_reservation_instance_usage.deserialize_aws_json_1_1(
                item
            )
        )
    return out
