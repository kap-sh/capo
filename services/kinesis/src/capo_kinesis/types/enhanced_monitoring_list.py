"""Generated from Smithy shape ``com.amazonaws.kinesis#EnhancedMonitoringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.enhanced_metrics

EnhancedMonitoringList: TypeAlias = list[
    "capo_kinesis.types.enhanced_metrics.EnhancedMetrics"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EnhancedMonitoringList:
    import capo_kinesis.types.enhanced_metrics

    out: EnhancedMonitoringList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.enhanced_metrics._deserialize_aws_json_1_1(item))
    return out
