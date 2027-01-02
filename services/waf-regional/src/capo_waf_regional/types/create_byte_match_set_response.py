"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateByteMatchSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.byte_match_set
    import capo_waf_regional.types.change_token


class CreateByteMatchSetResponse(TypedDict, closed=True):
    byte_match_set: NotRequired["capo_waf_regional.types.byte_match_set.ByteMatchSet"]
    """<p>A <a>ByteMatchSet</a> that contains no <code>ByteMatchTuple</code> objects.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateByteMatchSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateByteMatchSetResponse:
    out: CreateByteMatchSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ByteMatchSet") is not None:
        import capo_waf_regional.types.byte_match_set

        out["byte_match_set"] = (
            capo_waf_regional.types.byte_match_set._deserialize_aws_json_1_1(
                data["ByteMatchSet"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
