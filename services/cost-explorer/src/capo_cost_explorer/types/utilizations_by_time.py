"""Generated from Smithy shape ``com.amazonaws.costexplorer#UtilizationsByTime``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.utilization_by_time

UtilizationsByTime: TypeAlias = list[
    "capo_cost_explorer.types.utilization_by_time.UtilizationByTime"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UtilizationsByTime:
    import capo_cost_explorer.types.utilization_by_time

    out: UtilizationsByTime = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.utilization_by_time._deserialize_aws_json_1_1(item)
        )
    return out
