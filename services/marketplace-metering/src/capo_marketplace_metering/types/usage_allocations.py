"""Generated from Smithy shape ``com.amazonaws.marketplacemetering#UsageAllocations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_metering.types.usage_allocation

UsageAllocations: TypeAlias = list[
    "capo_marketplace_metering.types.usage_allocation.UsageAllocation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UsageAllocations) -> list:
    import capo_marketplace_metering.types.usage_allocation

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_metering.types.usage_allocation._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> UsageAllocations:
    import capo_marketplace_metering.types.usage_allocation

    out: UsageAllocations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_metering.types.usage_allocation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
