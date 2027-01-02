"""Generated from Smithy shape ``com.amazonaws.iot#TopicRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.topic_rule_list_item

TopicRuleList: TypeAlias = list["capo_iot.types.topic_rule_list_item.TopicRuleListItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TopicRuleList:
    import capo_iot.types.topic_rule_list_item

    out: TopicRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.topic_rule_list_item._deserialize_json(item))
    return out
