"""Generated from Smithy shape ``com.amazonaws.guardduty#DeleteCustomDetectionRuleOrgConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.association_mode
    import capo_guardduty.types.rule_id


class DeleteCustomDetectionRuleOrgConfigurationRequest(TypedDict, closed=True):
    rule_id: "capo_guardduty.types.rule_id.RuleId"
    """<p>The unique identifier for the custom detection rule.</p>"""
    mode: NotRequired["capo_guardduty.types.association_mode.AssociationMode"]
    """<p>The execution mode of the organization configuration to delete. Valid values: <code>LIVE</code> | <code>DRY_RUN</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCustomDetectionRuleOrgConfigurationRequest) -> dict:
    out: dict = {}
    return out
