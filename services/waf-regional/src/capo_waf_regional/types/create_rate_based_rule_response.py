"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateRateBasedRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.rate_based_rule


class CreateRateBasedRuleResponse(TypedDict, closed=True):
    rule: NotRequired["capo_waf_regional.types.rate_based_rule.RateBasedRule"]
    """<p>The <a>RateBasedRule</a> that is returned in the <code>CreateRateBasedRule</code> response.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateRateBasedRule</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRateBasedRuleResponse:
    out: CreateRateBasedRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rule") is not None:
        import capo_waf_regional.types.rate_based_rule

        out["rule"] = capo_waf_regional.types.rate_based_rule._deserialize_aws_json_1_1(
            data["Rule"]
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
