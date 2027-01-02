"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ApplicationComponentStrategies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_component_strategy

ApplicationComponentStrategies: TypeAlias = list[
    "capo_migrationhubstrategy.types.application_component_strategy.ApplicationComponentStrategy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationComponentStrategies:
    import capo_migrationhubstrategy.types.application_component_strategy

    out: ApplicationComponentStrategies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.application_component_strategy._deserialize_json(
                item
            )
        )
    return out
