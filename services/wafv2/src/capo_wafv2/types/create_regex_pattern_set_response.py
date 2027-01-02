"""Generated from Smithy shape ``com.amazonaws.wafv2#CreateRegexPatternSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.regex_pattern_set_summary


class CreateRegexPatternSetResponse(TypedDict, closed=True):
    summary: NotRequired[
        "capo_wafv2.types.regex_pattern_set_summary.RegexPatternSetSummary"
    ]
    """<p>High-level information about a <a>RegexPatternSet</a>, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a <code>RegexPatternSet</code>, and the ARN, that you provide to the <a>RegexPatternSetReferenceStatement</a> to use the pattern set in a <a>Rule</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRegexPatternSetResponse:
    out: CreateRegexPatternSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Summary") is not None:
        import capo_wafv2.types.regex_pattern_set_summary

        out["summary"] = (
            capo_wafv2.types.regex_pattern_set_summary._deserialize_aws_json_1_1(
                data["Summary"]
            )
        )
    return out
