"""Generated from Smithy shape ``com.amazonaws.rbin#DeleteRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.rule_identifier


class DeleteRuleRequest(TypedDict, closed=True):
    identifier: "capo_rbin.types.rule_identifier.RuleIdentifier"
    """<p>The unique ID of the retention rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRuleRequest) -> dict:
    out: dict = {}
    return out
