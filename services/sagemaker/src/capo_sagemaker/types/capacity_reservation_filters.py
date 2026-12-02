"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_filter

CapacityReservationFilters: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_filter.CapacityReservationFilter"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationFilters) -> list:
    import capo_sagemaker.types.capacity_reservation_filter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.capacity_reservation_filter.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> CapacityReservationFilters:
    import capo_sagemaker.types.capacity_reservation_filter

    out: CapacityReservationFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.capacity_reservation_filter.deserialize_aws_json_1_1(
                item
            )
        )
    return out
