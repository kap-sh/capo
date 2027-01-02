"""Generated from Smithy shape ``com.amazonaws.ecr#PullThroughCacheRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.pull_through_cache_rule

PullThroughCacheRuleList: TypeAlias = list[
    "capo_ecr.types.pull_through_cache_rule.PullThroughCacheRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PullThroughCacheRuleList:
    import capo_ecr.types.pull_through_cache_rule

    out: PullThroughCacheRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.pull_through_cache_rule._deserialize_aws_json_1_1(item)
        )
    return out
