"""Generated from Smithy shape ``com.amazonaws.iot#ListTopicRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.topic_rule_list


class ListTopicRulesResponse(TypedDict, closed=True):
    rules: NotRequired["capo_iot.types.topic_rule_list.TopicRuleList"]
    """<p>The rules.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTopicRulesResponse:
    out: ListTopicRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("rules") is not None:
        import capo_iot.types.topic_rule_list

        out["rules"] = capo_iot.types.topic_rule_list._deserialize_json(data["rules"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
