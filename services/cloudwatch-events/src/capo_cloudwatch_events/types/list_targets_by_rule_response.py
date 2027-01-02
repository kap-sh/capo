"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ListTargetsByRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.next_token
    import capo_cloudwatch_events.types.target_list


class ListTargetsByRuleResponse(TypedDict, closed=True):
    targets: NotRequired["capo_cloudwatch_events.types.target_list.TargetList"]
    """<p>The targets assigned to the rule.</p>"""
    next_token: NotRequired["capo_cloudwatch_events.types.next_token.NextToken"]
    """<p>Indicates whether there are additional results to retrieve. If there are no more results, the value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTargetsByRuleResponse:
    out: ListTargetsByRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Targets") is not None:
        import capo_cloudwatch_events.types.target_list

        out["targets"] = (
            capo_cloudwatch_events.types.target_list._deserialize_aws_json_1_1(
                data["Targets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
