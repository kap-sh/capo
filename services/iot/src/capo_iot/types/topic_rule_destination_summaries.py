"""Generated from Smithy shape ``com.amazonaws.iot#TopicRuleDestinationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.topic_rule_destination_summary

TopicRuleDestinationSummaries: TypeAlias = list[
    "capo_iot.types.topic_rule_destination_summary.TopicRuleDestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TopicRuleDestinationSummaries:
    import capo_iot.types.topic_rule_destination_summary

    out: TopicRuleDestinationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.topic_rule_destination_summary._deserialize_json(item)
        )
    return out
