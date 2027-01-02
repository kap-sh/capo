"""Generated from Smithy shape ``com.amazonaws.wafregional#XssMatchSetUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_action
    import capo_waf_regional.types.xss_match_tuple


class XssMatchSetUpdate(TypedDict, closed=True):
    action: "capo_waf_regional.types.change_action.ChangeAction"
    """<p>Specify <code>INSERT</code> to add an <a>XssMatchSetUpdate</a> to an <a>XssMatchSet</a>. Use <code>DELETE</code> to remove an <code>XssMatchSetUpdate</code> from an <code>XssMatchSet</code>.</p>"""
    xss_match_tuple: "capo_waf_regional.types.xss_match_tuple.XssMatchTuple"
    """<p>Specifies the part of a web request that you want AWS WAF to inspect for cross-site scripting attacks and, if you want AWS WAF to inspect a header, the name of the header.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: XssMatchSetUpdate) -> dict:
    out: dict = {}
    import capo_waf_regional.types.change_action

    out["Action"] = capo_waf_regional.types.change_action._serialize_aws_json_1_1(
        value["action"]
    )
    import capo_waf_regional.types.xss_match_tuple

    out["XssMatchTuple"] = (
        capo_waf_regional.types.xss_match_tuple._serialize_aws_json_1_1(
            value["xss_match_tuple"]
        )
    )
    return out
