"""Generated from Smithy shape ``com.amazonaws.iot#GetTopicRuleDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.topic_rule_destination


class GetTopicRuleDestinationResponse(TypedDict, closed=True):
    topic_rule_destination: NotRequired[
        "capo_iot.types.topic_rule_destination.TopicRuleDestination"
    ]
    """<p>The topic rule destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTopicRuleDestinationResponse:
    out: GetTopicRuleDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("topicRuleDestination") is not None:
        import capo_iot.types.topic_rule_destination

        out["topic_rule_destination"] = (
            capo_iot.types.topic_rule_destination._deserialize_json(
                data["topicRuleDestination"]
            )
        )
    return out
