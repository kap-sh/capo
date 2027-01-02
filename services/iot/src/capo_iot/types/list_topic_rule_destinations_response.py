"""Generated from Smithy shape ``com.amazonaws.iot#ListTopicRuleDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.topic_rule_destination_summaries


class ListTopicRuleDestinationsResponse(TypedDict, closed=True):
    destination_summaries: NotRequired[
        "capo_iot.types.topic_rule_destination_summaries.TopicRuleDestinationSummaries"
    ]
    """<p>Information about a topic rule destination.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTopicRuleDestinationsResponse:
    out: ListTopicRuleDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinationSummaries") is not None:
        import capo_iot.types.topic_rule_destination_summaries

        out["destination_summaries"] = (
            capo_iot.types.topic_rule_destination_summaries._deserialize_json(
                data["destinationSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
