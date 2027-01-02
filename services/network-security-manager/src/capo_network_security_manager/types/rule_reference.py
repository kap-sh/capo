"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#RuleReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.rule_identifier


class RuleReference(TypedDict, closed=True):
    rule_identifier: (
        "capo_network_security_manager.types.rule_identifier.RuleIdentifier"
    )
    """<p>The identifier of the rule. This is the rule's Amazon Resource Name (ARN).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleReference) -> dict:
    out: dict = {}
    out["ruleIdentifier"] = value["rule_identifier"]
    return out
