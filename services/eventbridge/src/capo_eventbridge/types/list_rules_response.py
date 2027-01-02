"""Generated from Smithy shape ``com.amazonaws.eventbridge#ListRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.next_token
    import capo_eventbridge.types.rule_response_list


class ListRulesResponse(TypedDict, closed=True):
    rules: NotRequired["capo_eventbridge.types.rule_response_list.RuleResponseList"]
    """<p>The rules that match the specified criteria.</p>"""
    next_token: NotRequired["capo_eventbridge.types.next_token.NextToken"]
    """<p>A token indicating there are more results available. If there are no more results, no token is included in the response.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRulesResponse:
    out: ListRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_eventbridge.types.rule_response_list

        out["rules"] = (
            capo_eventbridge.types.rule_response_list._deserialize_aws_json_1_1(
                data["Rules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
