"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_filter

CapacityReservationFilters: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_filter.CapacityReservationFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacityReservationFilters) -> list:
    import capo_sagemaker.types.capacity_reservation_filter

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.capacity_reservation_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out
