"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorScorerStatList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_scorer_stat

ModelMonitorScorerStatList: TypeAlias = list[
    "capo_sagemaker.types.model_monitor_scorer_stat.ModelMonitorScorerStat"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelMonitorScorerStatList:
    import capo_sagemaker.types.model_monitor_scorer_stat

    out: ModelMonitorScorerStatList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_monitor_scorer_stat._deserialize_aws_json_1_1(
                item
            )
        )
    return out
