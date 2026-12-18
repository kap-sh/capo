"""Generated from Smithy shape ``com.amazonaws.iot#DisableTopicRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_name


class DisableTopicRuleRequest(TypedDict, closed=True):
    rule_name: "capo_iot.types.rule_name.RuleName"
    """<p>The name of the rule to disable.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisableTopicRuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisableTopicRuleRequest:
    out: DisableTopicRuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("ruleName") is not None:
        out["rule_name"] = data["ruleName"]
    else:
        out["rule_name"] = ""
    return out
