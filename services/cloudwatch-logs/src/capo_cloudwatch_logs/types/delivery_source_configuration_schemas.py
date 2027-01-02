"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DeliverySourceConfigurationSchemas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.delivery_source_configuration_schema

DeliverySourceConfigurationSchemas: TypeAlias = list[
    "capo_cloudwatch_logs.types.delivery_source_configuration_schema.DeliverySourceConfigurationSchema"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeliverySourceConfigurationSchemas:
    import capo_cloudwatch_logs.types.delivery_source_configuration_schema

    out: DeliverySourceConfigurationSchemas = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.delivery_source_configuration_schema._deserialize_aws_json_1_1(
                item
            )
        )
    return out
