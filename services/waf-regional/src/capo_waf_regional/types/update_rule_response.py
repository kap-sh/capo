"""Generated from Smithy shape ``com.amazonaws.wafregional#UpdateRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token


class UpdateRuleResponse(TypedDict, closed=True):
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>UpdateRule</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRuleResponse:
    out: UpdateRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
