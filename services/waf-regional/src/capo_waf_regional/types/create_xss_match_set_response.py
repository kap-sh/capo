"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateXssMatchSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.xss_match_set


class CreateXssMatchSetResponse(TypedDict, closed=True):
    xss_match_set: NotRequired["capo_waf_regional.types.xss_match_set.XssMatchSet"]
    """<p>An <a>XssMatchSet</a>.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateXssMatchSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateXssMatchSetResponse:
    out: CreateXssMatchSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("XssMatchSet") is not None:
        import capo_waf_regional.types.xss_match_set

        out["xss_match_set"] = (
            capo_waf_regional.types.xss_match_set._deserialize_aws_json_1_1(
                data["XssMatchSet"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
