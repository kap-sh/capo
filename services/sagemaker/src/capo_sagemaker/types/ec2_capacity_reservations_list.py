"""Generated from Smithy shape ``com.amazonaws.sagemaker#Ec2CapacityReservationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ec2_capacity_reservation

Ec2CapacityReservationsList: TypeAlias = list[
    "capo_sagemaker.types.ec2_capacity_reservation.Ec2CapacityReservation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Ec2CapacityReservationsList:
    import capo_sagemaker.types.ec2_capacity_reservation

    out: Ec2CapacityReservationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ec2_capacity_reservation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
