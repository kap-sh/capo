"""Generated from Smithy shape ``com.amazonaws.configservice#AggregatedSourceStatusTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregated_source_status_type

AggregatedSourceStatusTypeList: TypeAlias = list[
    "capo_config_service.types.aggregated_source_status_type.AggregatedSourceStatusType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AggregatedSourceStatusTypeList) -> list:
    import capo_config_service.types.aggregated_source_status_type

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.aggregated_source_status_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
