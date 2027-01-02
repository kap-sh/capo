"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationOperationInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_operation_info

ApplicationOperationInfoList: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.application_operation_info.ApplicationOperationInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationOperationInfoList:
    import capo_kinesis_analytics_v2.types.application_operation_info

    out: ApplicationOperationInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.application_operation_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
