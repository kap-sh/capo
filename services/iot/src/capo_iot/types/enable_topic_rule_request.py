"""Generated from Smithy shape ``com.amazonaws.iot#EnableTopicRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_name


class EnableTopicRuleRequest(TypedDict, closed=True):
    rule_name: "capo_iot.types.rule_name.RuleName"
    """<p>The name of the topic rule to enable.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnableTopicRuleRequest) -> dict:
    out: dict = {}
    return out
