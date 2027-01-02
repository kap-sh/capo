"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateWebACLResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.web_acl


class CreateWebACLResponse(TypedDict, closed=True):
    web_acl: NotRequired["capo_waf_regional.types.web_acl.WebACL"]
    """<p>The <a>WebACL</a> returned in the <code>CreateWebACL</code> response.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateWebACL</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWebACLResponse:
    out: CreateWebACLResponse = {}  # type: ignore[typeddict-item]
    if data.get("WebACL") is not None:
        import capo_waf_regional.types.web_acl

        out["web_acl"] = capo_waf_regional.types.web_acl._deserialize_aws_json_1_1(
            data["WebACL"]
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
