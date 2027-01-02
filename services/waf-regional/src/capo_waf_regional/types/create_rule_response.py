"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.rule


class CreateRuleResponse(TypedDict, closed=True):
    rule: NotRequired["capo_waf_regional.types.rule.Rule"]
    """<p>The <a>Rule</a> returned in the <code>CreateRule</code> response.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateRule</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRuleResponse:
    out: CreateRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rule") is not None:
        import capo_waf_regional.types.rule

        out["rule"] = capo_waf_regional.types.rule._deserialize_aws_json_1_1(
            data["Rule"]
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
