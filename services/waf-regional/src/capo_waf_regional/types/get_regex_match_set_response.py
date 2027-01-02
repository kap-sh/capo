"""Generated from Smithy shape ``com.amazonaws.wafregional#GetRegexMatchSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_match_set


class GetRegexMatchSetResponse(TypedDict, closed=True):
    regex_match_set: NotRequired[
        "capo_waf_regional.types.regex_match_set.RegexMatchSet"
    ]
    """<p>Information about the <a>RegexMatchSet</a> that you specified in the <code>GetRegexMatchSet</code> request. For more information, see <a>RegexMatchTuple</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRegexMatchSetResponse:
    out: GetRegexMatchSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegexMatchSet") is not None:
        import capo_waf_regional.types.regex_match_set

        out["regex_match_set"] = (
            capo_waf_regional.types.regex_match_set._deserialize_aws_json_1_1(
                data["RegexMatchSet"]
            )
        )
    return out
