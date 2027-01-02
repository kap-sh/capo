"""Generated from Smithy shape ``com.amazonaws.configservice#AggregatedSourceStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregated_source_status

AggregatedSourceStatusList: TypeAlias = list[
    "capo_config_service.types.aggregated_source_status.AggregatedSourceStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregatedSourceStatusList:
    import capo_config_service.types.aggregated_source_status

    out: AggregatedSourceStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregated_source_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
