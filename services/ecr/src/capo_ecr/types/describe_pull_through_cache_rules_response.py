"""Generated from Smithy shape ``com.amazonaws.ecr#DescribePullThroughCacheRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.next_token
    import capo_ecr.types.pull_through_cache_rule_list


class DescribePullThroughCacheRulesResponse(TypedDict, closed=True):
    pull_through_cache_rules: NotRequired[
        "capo_ecr.types.pull_through_cache_rule_list.PullThroughCacheRuleList"
    ]
    """<p>The details of the pull through cache rules.</p>"""
    next_token: NotRequired["capo_ecr.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribePullThroughCacheRulesRequest</code> request. When the results of a <code>DescribePullThroughCacheRulesRequest</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePullThroughCacheRulesResponse:
    out: DescribePullThroughCacheRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("pullThroughCacheRules") is not None:
        import capo_ecr.types.pull_through_cache_rule_list

        out["pull_through_cache_rules"] = (
            capo_ecr.types.pull_through_cache_rule_list._deserialize_aws_json_1_1(
                data["pullThroughCacheRules"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
