"""Generated from Smithy shape ``com.amazonaws.wafregional#RegexMatchSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_match_tuples
    import capo_waf_regional.types.resource_id
    import capo_waf_regional.types.resource_name


class RegexMatchSet(TypedDict, closed=True):
    regex_match_set_id: NotRequired["capo_waf_regional.types.resource_id.ResourceId"]
    """<p>The <code>RegexMatchSetId</code> for a <code>RegexMatchSet</code>. You use <code>RegexMatchSetId</code> to get information about a <code>RegexMatchSet</code> (see <a>GetRegexMatchSet</a>), update a <code>RegexMatchSet</code> (see <a>UpdateRegexMatchSet</a>), insert a <code>RegexMatchSet</code> into a <code>Rule</code> or delete one from a <code>Rule</code> (see <a>UpdateRule</a>), and delete a <code>RegexMatchSet</code> from AWS WAF (see <a>DeleteRegexMatchSet</a>).</p> <p> <code>RegexMatchSetId</code> is returned by <a>CreateRegexMatchSet</a> and by <a>ListRegexMatchSets</a>.</p>"""
    name: NotRequired["capo_waf_regional.types.resource_name.ResourceName"]
    """<p>A friendly name or description of the <a>RegexMatchSet</a>. You can't change <code>Name</code> after you create a <code>RegexMatchSet</code>.</p>"""
    regex_match_tuples: NotRequired[
        "capo_waf_regional.types.regex_match_tuples.RegexMatchTuples"
    ]
    """<p>Contains an array of <a>RegexMatchTuple</a> objects. Each <code>RegexMatchTuple</code> object contains: </p> <ul> <li> <p>The part of a web request that you want AWS WAF to inspect, such as a query string or the value of the <code>User-Agent</code> header. </p> </li> <li> <p>The identifier of the pattern (a regular expression) that you want AWS WAF to look for. For more information, see <a>RegexPatternSet</a>.</p> </li> <li> <p>Whether to perform any conversions on the request, such as converting it to lowercase, before inspecting it for the specified string.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegexMatchSet:
    out: RegexMatchSet = {}  # type: ignore[typeddict-item]
    if data.get("RegexMatchSetId") is not None:
        out["regex_match_set_id"] = data["RegexMatchSetId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RegexMatchTuples") is not None:
        import capo_waf_regional.types.regex_match_tuples

        out["regex_match_tuples"] = (
            capo_waf_regional.types.regex_match_tuples._deserialize_aws_json_1_1(
                data["RegexMatchTuples"]
            )
        )
    return out
