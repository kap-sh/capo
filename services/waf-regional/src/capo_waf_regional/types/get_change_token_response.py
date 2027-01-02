"""Generated from Smithy shape ``com.amazonaws.wafregional#GetChangeTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token


class GetChangeTokenResponse(TypedDict, closed=True):
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used in the request. Use this value in a <code>GetChangeTokenStatus</code> request to get the current status of the request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetChangeTokenResponse:
    out: GetChangeTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
