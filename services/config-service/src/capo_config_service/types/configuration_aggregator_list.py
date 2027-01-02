"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationAggregatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.configuration_aggregator

ConfigurationAggregatorList: TypeAlias = list[
    "capo_config_service.types.configuration_aggregator.ConfigurationAggregator"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationAggregatorList:
    import capo_config_service.types.configuration_aggregator

    out: ConfigurationAggregatorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.configuration_aggregator._deserialize_aws_json_1_1(
                item
            )
        )
    return out
