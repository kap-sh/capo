"""Generated from Smithy shape ``com.amazonaws.sagemaker#AICloudWatchLogsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_cloud_watch_logs

AICloudWatchLogsList: TypeAlias = list[
    "capo_sagemaker.types.ai_cloud_watch_logs.AICloudWatchLogs"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AICloudWatchLogsList:
    import capo_sagemaker.types.ai_cloud_watch_logs

    out: AICloudWatchLogsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_cloud_watch_logs._deserialize_aws_json_1_1(item)
        )
    return out
