"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CapacityProviderStrategy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.capacity_provider_strategy_item

CapacityProviderStrategy: TypeAlias = list[
    "capo_cloudwatch_events.types.capacity_provider_strategy_item.CapacityProviderStrategyItem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacityProviderStrategy) -> list:
    import capo_cloudwatch_events.types.capacity_provider_strategy_item

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.capacity_provider_strategy_item._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CapacityProviderStrategy:
    import capo_cloudwatch_events.types.capacity_provider_strategy_item

    out: CapacityProviderStrategy = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.capacity_provider_strategy_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
