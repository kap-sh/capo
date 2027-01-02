"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalRateBasedRuleMatchPredicateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate

AwsWafRegionalRateBasedRuleMatchPredicateList: TypeAlias = list[
    "capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate.AwsWafRegionalRateBasedRuleMatchPredicate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalRateBasedRuleMatchPredicateList) -> list:
    import capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsWafRegionalRateBasedRuleMatchPredicateList:
    import capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate

    out: AwsWafRegionalRateBasedRuleMatchPredicateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_waf_regional_rate_based_rule_match_predicate._deserialize_json(
                item
            )
        )
    return out
