"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_filter_value

CapacityReservationFilterValues: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_filter_value.CapacityReservationFilterValue"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationFilterValues) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> CapacityReservationFilterValues:
    return [item for item in data if item is not None]
