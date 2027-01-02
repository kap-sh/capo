"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentBlueprintConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.environment_blueprint_configuration_item

EnvironmentBlueprintConfigurations: TypeAlias = list[
    "capo_datazone.types.environment_blueprint_configuration_item.EnvironmentBlueprintConfigurationItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentBlueprintConfigurations:
    import capo_datazone.types.environment_blueprint_configuration_item

    out: EnvironmentBlueprintConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.environment_blueprint_configuration_item._deserialize_json(
                item
            )
        )
    return out
