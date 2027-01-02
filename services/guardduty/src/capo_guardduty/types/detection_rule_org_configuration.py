"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectionRuleOrgConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.association_mode
    import capo_guardduty.types.detection_rule_account_ids
    import capo_guardduty.types.detection_rule_configuration_status
    import capo_guardduty.types.rule_id
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class DetectionRuleOrgConfiguration(TypedDict, closed=True):
    rule_id: NotRequired["capo_guardduty.types.rule_id.RuleId"]
    """<p>The unique identifier for the custom detection rule.</p>"""
    mode: NotRequired["capo_guardduty.types.association_mode.AssociationMode"]
    """<p>The execution mode of the organization configuration. Valid values: <code>LIVE</code> | <code>DRY_RUN</code>.</p>"""
    status: NotRequired[
        "capo_guardduty.types.detection_rule_configuration_status.DetectionRuleConfigurationStatus"
    ]
    """<p>The configuration status. Valid values: <code>ACTIVE</code> | <code>PROCESSING</code> | <code>FAILED</code>.</p>"""
    status_reason: NotRequired["capo_guardduty.types.string.String"]
    """<p>The reason for the current configuration status.</p>"""
    include_account_ids: NotRequired[
        "capo_guardduty.types.detection_rule_account_ids.DetectionRuleAccountIds"
    ]
    """<p>A list of member account IDs included in the organization configuration. Mutually exclusive with <code>ExcludeAccountIds</code>.</p>"""
    exclude_account_ids: NotRequired[
        "capo_guardduty.types.detection_rule_account_ids.DetectionRuleAccountIds"
    ]
    """<p>A list of member account IDs excluded from the organization configuration. Mutually exclusive with <code>IncludeAccountIds</code>.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the organization configuration was created.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the organization configuration was last updated.</p>"""
    expires_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the organization configuration expires.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectionRuleOrgConfiguration:
    out: DetectionRuleOrgConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    if data.get("mode") is not None:
        import capo_guardduty.types.association_mode

        out["mode"] = capo_guardduty.types.association_mode._deserialize_json(
            data["mode"]
        )
    if data.get("status") is not None:
        import capo_guardduty.types.detection_rule_configuration_status

        out["status"] = (
            capo_guardduty.types.detection_rule_configuration_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("includeAccountIds") is not None:
        import capo_guardduty.types.detection_rule_account_ids

        out["include_account_ids"] = (
            capo_guardduty.types.detection_rule_account_ids._deserialize_json(
                data["includeAccountIds"]
            )
        )
    if data.get("excludeAccountIds") is not None:
        import capo_guardduty.types.detection_rule_account_ids

        out["exclude_account_ids"] = (
            capo_guardduty.types.detection_rule_account_ids._deserialize_json(
                data["excludeAccountIds"]
            )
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
