"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateRuleGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.rule_group


class CreateRuleGroupResponse(TypedDict, closed=True):
    rule_group: NotRequired["capo_waf_regional.types.rule_group.RuleGroup"]
    """<p>An empty <a>RuleGroup</a>.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateRuleGroup</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRuleGroupResponse:
    out: CreateRuleGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("RuleGroup") is not None:
        import capo_waf_regional.types.rule_group

        out["rule_group"] = (
            capo_waf_regional.types.rule_group._deserialize_aws_json_1_1(
                data["RuleGroup"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
