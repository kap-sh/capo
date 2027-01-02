"""Generated from Smithy shape ``com.amazonaws.configservice#BaseConfigurationItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.base_configuration_item

BaseConfigurationItems: TypeAlias = list[
    "capo_config_service.types.base_configuration_item.BaseConfigurationItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BaseConfigurationItems:
    import capo_config_service.types.base_configuration_item

    out: BaseConfigurationItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.base_configuration_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
