"""Generated from Smithy shape ``com.amazonaws.wafregional#GetRegexPatternSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_pattern_set


class GetRegexPatternSetResponse(TypedDict, closed=True):
    regex_pattern_set: NotRequired[
        "capo_waf_regional.types.regex_pattern_set.RegexPatternSet"
    ]
    """<p>Information about the <a>RegexPatternSet</a> that you specified in the <code>GetRegexPatternSet</code> request, including the identifier of the pattern set and the regular expression patterns you want AWS WAF to search for. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRegexPatternSetResponse:
    out: GetRegexPatternSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegexPatternSet") is not None:
        import capo_waf_regional.types.regex_pattern_set

        out["regex_pattern_set"] = (
            capo_waf_regional.types.regex_pattern_set._deserialize_aws_json_1_1(
                data["RegexPatternSet"]
            )
        )
    return out
