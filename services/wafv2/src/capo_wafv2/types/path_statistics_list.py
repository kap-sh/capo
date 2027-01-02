"""Generated from Smithy shape ``com.amazonaws.wafv2#PathStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.path_statistics

PathStatisticsList: TypeAlias = list["capo_wafv2.types.path_statistics.PathStatistics"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PathStatisticsList:
    import capo_wafv2.types.path_statistics

    out: PathStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.path_statistics._deserialize_aws_json_1_1(item))
    return out
