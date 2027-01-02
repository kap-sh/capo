"""Generated from Smithy shape ``com.amazonaws.waf#CreateSqlInjectionMatchSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf.types.change_token
    import capo_waf.types.sql_injection_match_set


class CreateSqlInjectionMatchSetResponse(TypedDict, closed=True):
    sql_injection_match_set: NotRequired[
        "capo_waf.types.sql_injection_match_set.SqlInjectionMatchSet"
    ]
    """<p>A <a>SqlInjectionMatchSet</a>.</p>"""
    change_token: NotRequired["capo_waf.types.change_token.ChangeToken"]
    """<p>The <code>ChangeToken</code> that you used to submit the <code>CreateSqlInjectionMatchSet</code> request. You can also use this value to query the status of the request. For more information, see <a>GetChangeTokenStatus</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSqlInjectionMatchSetResponse:
    out: CreateSqlInjectionMatchSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("SqlInjectionMatchSet") is not None:
        import capo_waf.types.sql_injection_match_set

        out["sql_injection_match_set"] = (
            capo_waf.types.sql_injection_match_set._deserialize_aws_json_1_1(
                data["SqlInjectionMatchSet"]
            )
        )
    if data.get("ChangeToken") is not None:
        out["change_token"] = data["ChangeToken"]
    return out
