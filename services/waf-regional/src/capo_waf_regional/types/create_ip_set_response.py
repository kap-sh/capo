"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateIPSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.ip_set


class CreateIPSetResponse(TypedDict, closed=True):
    ip_set: NotRequired["capo_waf_regional.types.ip_set.IPSet"]
    """<p>The <a>IPSet</a> returned in the <code>CreateIPSet</code> response.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateIPSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateIPSetResponse:
    out: CreateIPSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("IPSet") is not None:
        import capo_waf_regional.types.ip_set

        out["ip_set"] = capo_waf_regional.types.ip_set._deserialize_aws_json_1_1(
            data["IPSet"]
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
