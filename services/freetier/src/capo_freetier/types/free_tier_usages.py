"""Generated from Smithy shape ``com.amazonaws.freetier#FreeTierUsages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_freetier.types.free_tier_usage

FreeTierUsages: TypeAlias = list["capo_freetier.types.free_tier_usage.FreeTierUsage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> FreeTierUsages:
    import capo_freetier.types.free_tier_usage

    out: FreeTierUsages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_freetier.types.free_tier_usage._deserialize_aws_json_1_0(item))
    return out
