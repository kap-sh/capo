"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationResourceAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_resource_association

CapacityReservationResourceAssociations: TypeAlias = list[
    "capo_sagemaker.types.capacity_reservation_resource_association.CapacityReservationResourceAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CapacityReservationResourceAssociations:
    import capo_sagemaker.types.capacity_reservation_resource_association

    out: CapacityReservationResourceAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.capacity_reservation_resource_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
