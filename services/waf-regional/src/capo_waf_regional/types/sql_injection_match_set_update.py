"""Generated from Smithy shape ``com.amazonaws.wafregional#SqlInjectionMatchSetUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_action
    import capo_waf_regional.types.sql_injection_match_tuple


class SqlInjectionMatchSetUpdate(TypedDict, closed=True):
    action: "capo_waf_regional.types.change_action.ChangeAction"
    """<p>Specify <code>INSERT</code> to add a <a>SqlInjectionMatchSetUpdate</a> to a <a>SqlInjectionMatchSet</a>. Use <code>DELETE</code> to remove a <code>SqlInjectionMatchSetUpdate</code> from a <code>SqlInjectionMatchSet</code>.</p>"""
    sql_injection_match_tuple: (
        "capo_waf_regional.types.sql_injection_match_tuple.SqlInjectionMatchTuple"
    )
    """<p>Specifies the part of a web request that you want AWS WAF to inspect for snippets of malicious SQL code and, if you want AWS WAF to inspect a header, the name of the header.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqlInjectionMatchSetUpdate) -> dict:
    out: dict = {}
    import capo_waf_regional.types.change_action

    out["Action"] = capo_waf_regional.types.change_action._serialize_aws_json_1_1(
        value["action"]
    )
    import capo_waf_regional.types.sql_injection_match_tuple

    out["SqlInjectionMatchTuple"] = (
        capo_waf_regional.types.sql_injection_match_tuple._serialize_aws_json_1_1(
            value["sql_injection_match_tuple"]
        )
    )
    return out
