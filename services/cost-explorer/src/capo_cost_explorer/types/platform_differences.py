"""Generated from Smithy shape ``com.amazonaws.costexplorer#PlatformDifferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.platform_difference

PlatformDifferences: TypeAlias = list[
    "capo_cost_explorer.types.platform_difference.PlatformDifference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PlatformDifferences:
    import capo_cost_explorer.types.platform_difference

    out: PlatformDifferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.platform_difference._deserialize_aws_json_1_1(item)
        )
    return out
