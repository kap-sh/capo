"""Generated from Smithy shape ``com.amazonaws.iot#ReplaceTopicRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_name
    import capo_iot.types.topic_rule_payload


class ReplaceTopicRuleRequest(TypedDict, closed=True):
    rule_name: "capo_iot.types.rule_name.RuleName"
    """<p>The name of the rule.</p>"""
    topic_rule_payload: "capo_iot.types.topic_rule_payload.TopicRulePayload"
    """<p>The rule payload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReplaceTopicRuleRequest) -> dict:
    out: dict = {}
    import capo_iot.types.topic_rule_payload

    out["topicRulePayload"] = capo_iot.types.topic_rule_payload._serialize_json(
        value["topic_rule_payload"]
    )
    return out
