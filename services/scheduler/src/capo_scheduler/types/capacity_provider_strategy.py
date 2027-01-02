"""Generated from Smithy shape ``com.amazonaws.scheduler#CapacityProviderStrategy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_scheduler.types.capacity_provider_strategy_item

CapacityProviderStrategy: TypeAlias = list[
    "capo_scheduler.types.capacity_provider_strategy_item.CapacityProviderStrategyItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityProviderStrategy) -> list:
    import capo_scheduler.types.capacity_provider_strategy_item

    out: list = []
    for item in value:
        out.append(
            capo_scheduler.types.capacity_provider_strategy_item._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CapacityProviderStrategy:
    import capo_scheduler.types.capacity_provider_strategy_item

    out: CapacityProviderStrategy = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_scheduler.types.capacity_provider_strategy_item._deserialize_json(item)
        )
    return out
