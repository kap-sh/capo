"""Generated from Smithy shape ``com.amazonaws.wafregional#GetSqlInjectionMatchSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.sql_injection_match_set


class GetSqlInjectionMatchSetResponse(TypedDict, closed=True):
    sql_injection_match_set: NotRequired[
        "capo_waf_regional.types.sql_injection_match_set.SqlInjectionMatchSet"
    ]
    """<p>Information about the <a>SqlInjectionMatchSet</a> that you specified in the <code>GetSqlInjectionMatchSet</code> request. For more information, see the following topics:</p> <ul> <li> <p> <a>SqlInjectionMatchSet</a>: Contains <code>Name</code>, <code>SqlInjectionMatchSetId</code>, and an array of <code>SqlInjectionMatchTuple</code> objects</p> </li> <li> <p> <a>SqlInjectionMatchTuple</a>: Each <code>SqlInjectionMatchTuple</code> object contains <code>FieldToMatch</code> and <code>TextTransformation</code> </p> </li> <li> <p> <a>FieldToMatch</a>: Contains <code>Data</code> and <code>Type</code> </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSqlInjectionMatchSetResponse:
    out: GetSqlInjectionMatchSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("SqlInjectionMatchSet") is not None:
        import capo_waf_regional.types.sql_injection_match_set

        out["sql_injection_match_set"] = (
            capo_waf_regional.types.sql_injection_match_set._deserialize_aws_json_1_1(
                data["SqlInjectionMatchSet"]
            )
        )
    return out
