"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateCustomDetectionRuleOrgConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.association_mode
    import capo_guardduty.types.client_token
    import capo_guardduty.types.detection_rule_account_ids
    import capo_guardduty.types.rule_id


class CreateCustomDetectionRuleOrgConfigurationRequest(TypedDict, closed=True):
    rule_id: NotRequired["capo_guardduty.types.rule_id.RuleId"]
    """<p>The unique identifier for the custom detection rule.</p>"""
    mode: NotRequired["capo_guardduty.types.association_mode.AssociationMode"]
    """<p>The execution mode of the organization configuration. Valid values: <code>LIVE</code> | <code>DRY_RUN</code>.</p>"""
    include_account_ids: NotRequired[
        "capo_guardduty.types.detection_rule_account_ids.DetectionRuleAccountIds"
    ]
    """<p>The account IDs to include in the organization configuration. Mutually exclusive with <code>ExcludeAccountIds</code>.</p>"""
    exclude_account_ids: NotRequired[
        "capo_guardduty.types.detection_rule_account_ids.DetectionRuleAccountIds"
    ]
    """<p>The account IDs to exclude from the organization configuration. Mutually exclusive with <code>IncludeAccountIds</code>.</p>"""
    client_token: NotRequired["capo_guardduty.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCustomDetectionRuleOrgConfigurationRequest) -> dict:
    out: dict = {}
    if "rule_id" in value:
        out["ruleId"] = value["rule_id"]
    if "mode" in value:
        import capo_guardduty.types.association_mode

        out["mode"] = capo_guardduty.types.association_mode._serialize_json(
            value["mode"]
        )
    if "include_account_ids" in value:
        import capo_guardduty.types.detection_rule_account_ids

        out["includeAccountIds"] = (
            capo_guardduty.types.detection_rule_account_ids._serialize_json(
                value["include_account_ids"]
            )
        )
    if "exclude_account_ids" in value:
        import capo_guardduty.types.detection_rule_account_ids

        out["excludeAccountIds"] = (
            capo_guardduty.types.detection_rule_account_ids._serialize_json(
                value["exclude_account_ids"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
