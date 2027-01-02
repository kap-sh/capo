"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.configuration_item

ConfigurationItemList: TypeAlias = list[
    "capo_config_service.types.configuration_item.ConfigurationItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationItemList:
    import capo_config_service.types.configuration_item

    out: ConfigurationItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.configuration_item._deserialize_aws_json_1_1(item)
        )
    return out
