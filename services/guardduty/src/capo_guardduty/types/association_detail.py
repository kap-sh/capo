"""Generated from Smithy shape ``com.amazonaws.guardduty#AssociationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.association_id
    import capo_guardduty.types.association_mode
    import capo_guardduty.types.detection_rule_arn
    import capo_guardduty.types.rule_id
    import capo_guardduty.types.timestamp


class AssociationDetail(TypedDict, closed=True):
    association_id: NotRequired["capo_guardduty.types.association_id.AssociationId"]
    """<p>The unique identifier for the association.</p>"""
    arn: NotRequired["capo_guardduty.types.detection_rule_arn.DetectionRuleArn"]
    """<p>The Amazon Resource Name (ARN) of the association.</p>"""
    rule_id: NotRequired["capo_guardduty.types.rule_id.RuleId"]
    """<p>The unique identifier for the custom detection rule.</p>"""
    account_id: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID associated with this rule association.</p>"""
    mode: NotRequired["capo_guardduty.types.association_mode.AssociationMode"]
    """<p>The rule execution mode. Valid values: <code>LIVE</code> | <code>DRY_RUN</code>.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the association was created.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the association was last updated.</p>"""
    expires_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the association expires.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociationDetail:
    out: AssociationDetail = {}  # type: ignore[typeddict-item]
    if data.get("associationId") is not None:
        out["association_id"] = data["associationId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("mode") is not None:
        import capo_guardduty.types.association_mode

        out["mode"] = capo_guardduty.types.association_mode._deserialize_json(
            data["mode"]
        )
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_guardduty.types.timestamp

        out["updated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("expiresAt") is not None:
        import capo_guardduty.types.timestamp

        out["expires_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["expiresAt"]
        )
    return out
