"""Generated from Smithy shape ``com.amazonaws.wafregional#CreateRegexPatternSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_token
    import capo_waf_regional.types.regex_pattern_set


class CreateRegexPatternSetResponse(TypedDict, closed=True):
    regex_pattern_set: NotRequired[
        "capo_waf_regional.types.regex_pattern_set.RegexPatternSet"
    ]
    """<p>A <a>RegexPatternSet</a> that contains no objects.</p>"""
    change_token: NotRequired["capo_waf_regional.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateRegexPatternSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRegexPatternSetResponse:
    out: CreateRegexPatternSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegexPatternSet") is not None:
        import capo_waf_regional.types.regex_pattern_set

        out["regex_pattern_set"] = (
            capo_waf_regional.types.regex_pattern_set._deserialize_aws_json_1_1(
                data["RegexPatternSet"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
