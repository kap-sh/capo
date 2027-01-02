"""Generated from Smithy shape ``com.amazonaws.costexplorer#TargetInstancesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.target_instance

TargetInstancesList: TypeAlias = list[
    "capo_cost_explorer.types.target_instance.TargetInstance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TargetInstancesList:
    import capo_cost_explorer.types.target_instance

    out: TargetInstancesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.target_instance._deserialize_aws_json_1_1(item)
        )
    return out
