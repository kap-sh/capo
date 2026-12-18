"""Generated from Smithy shape ``com.amazonaws.iot#GetTopicRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_name


class GetTopicRuleRequest(TypedDict, closed=True):
    rule_name: "capo_iot.types.rule_name.RuleName"
    """<p>The name of the rule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTopicRuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTopicRuleRequest:
    out: GetTopicRuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("ruleName") is not None:
        out["rule_name"] = data["ruleName"]
    else:
        out["rule_name"] = ""
    return out
