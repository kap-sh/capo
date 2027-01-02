"""Generated from Smithy shape ``com.amazonaws.sagemaker#ReservedCapacityOfferings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.reserved_capacity_offering

ReservedCapacityOfferings: TypeAlias = list[
    "capo_sagemaker.types.reserved_capacity_offering.ReservedCapacityOffering"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservedCapacityOfferings:
    import capo_sagemaker.types.reserved_capacity_offering

    out: ReservedCapacityOfferings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.reserved_capacity_offering._deserialize_aws_json_1_1(
                item
            )
        )
    return out
