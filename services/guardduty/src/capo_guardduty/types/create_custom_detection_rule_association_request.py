"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateCustomDetectionRuleAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.association_mode
    import capo_guardduty.types.client_token
    import capo_guardduty.types.rule_id
    import capo_guardduty.types.tag_map


class CreateCustomDetectionRuleAssociationRequest(TypedDict, closed=True):
    rule_id: NotRequired["capo_guardduty.types.rule_id.RuleId"]
    """<p>The unique identifier for the custom detection rule.</p>"""
    mode: NotRequired["capo_guardduty.types.association_mode.AssociationMode"]
    """<p>The rule execution mode. Valid values: <code>LIVE</code> | <code>DRY_RUN</code>.</p>"""
    client_token: NotRequired["capo_guardduty.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. Maximum 64 characters.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags to be added to the new custom detection rule association resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCustomDetectionRuleAssociationRequest) -> dict:
    out: dict = {}
    if "rule_id" in value:
        out["ruleId"] = value["rule_id"]
    if "mode" in value:
        import capo_guardduty.types.association_mode

        out["mode"] = capo_guardduty.types.association_mode._serialize_json(
            value["mode"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._serialize_json(value["tags"])
    return out
