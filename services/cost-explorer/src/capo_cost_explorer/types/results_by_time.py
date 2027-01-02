"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResultsByTime``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.result_by_time

ResultsByTime: TypeAlias = list["capo_cost_explorer.types.result_by_time.ResultByTime"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResultsByTime:
    import capo_cost_explorer.types.result_by_time

    out: ResultsByTime = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.result_by_time._deserialize_aws_json_1_1(item)
        )
    return out
