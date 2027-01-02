"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_summary

CapacityReservationSummaries: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_summary.CapacityReservationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CapacityReservationSummaries:
    import capo_sagemaker.types.capacity_reservation_summary

    out: CapacityReservationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.capacity_reservation_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
