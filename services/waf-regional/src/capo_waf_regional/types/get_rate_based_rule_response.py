"""Generated from Smithy shape ``com.amazonaws.wafregional#GetRateBasedRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.rate_based_rule


class GetRateBasedRuleResponse(TypedDict, closed=True):
    rule: NotRequired["capo_waf_regional.types.rate_based_rule.RateBasedRule"]
    """<p>Information about the <a>RateBasedRule</a> that you specified in the <code>GetRateBasedRule</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRateBasedRuleResponse:
    out: GetRateBasedRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rule") is not None:
        import capo_waf_regional.types.rate_based_rule

        out["rule"] = capo_waf_regional.types.rate_based_rule._deserialize_aws_json_1_1(
            data["Rule"]
        )
    return out
