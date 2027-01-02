"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationResourceUsageSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_resource_usage

CapacityReservationResourceUsageSet: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_resource_usage.CapacityReservationResourceUsage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CapacityReservationResourceUsageSet:
    import capo_sagemaker.types.capacity_reservation_resource_usage

    out: CapacityReservationResourceUsageSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.capacity_reservation_resource_usage._deserialize_aws_json_1_1(
                item
            )
        )
    return out
