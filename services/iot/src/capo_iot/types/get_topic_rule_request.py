"""Generated from Smithy shape ``com.amazonaws.iot#GetTopicRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.rule_name


class GetTopicRuleRequest(TypedDict, closed=True):
    rule_name: "capo_iot.types.rule_name.RuleName"
    """<p>The name of the rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTopicRuleRequest) -> dict:
    out: dict = {}
    return out
