"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.next_token
    import capo_cloudwatch_events.types.rule_response_list


class ListRulesResponse(TypedDict, closed=True):
    rules: NotRequired[
        "capo_cloudwatch_events.types.rule_response_list.RuleResponseList"
    ]
    """<p>The rules that match the specified criteria.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>Indicates whether there are additional results to retrieve. If there are no more results, the value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRulesResponse:
    out: ListRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_cloudwatch_events.types.rule_response_list

        out["rules"] = (
            capo_cloudwatch_events.types.rule_response_list._deserialize_aws_json_1_1(
                data["Rules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
