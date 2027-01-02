"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#GetTelemetryRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.is_replicated
    import capo_observabilityadmin.types.region
    import capo_observabilityadmin.types.region_statuses
    import capo_observabilityadmin.types.resource_arn
    import capo_observabilityadmin.types.rule_name
    import capo_observabilityadmin.types.telemetry_rule


class GetTelemetryRuleOutput(TypedDict, closed=True):
    rule_name: NotRequired["capo_observabilityadmin.types.rule_name.RuleName"]
    """<p> The name of the telemetry rule. </p>"""
    rule_arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p> The Amazon Resource Name (ARN) of the telemetry rule. </p>"""
    created_time_stamp: NotRequired["int"]
    """<p> The timestamp when the telemetry rule was created. </p>"""
    last_update_time_stamp: NotRequired["int"]
    """<p> The timestamp when the telemetry rule was last updated. </p>"""
    telemetry_rule: NotRequired[
        "capo_observabilityadmin.types.telemetry_rule.TelemetryRule"
    ]
    """<p> The configuration details of the telemetry rule. </p>"""
    home_region: NotRequired["capo_observabilityadmin.types.region.Region"]
    """<p> The Amazon Web Services Region where the telemetry rule was originally created. For replicated rules in spoke regions, this indicates the region that manages the rule. For rules created without multi-region scope, this field is not present. </p>"""
    is_replicated: NotRequired[
        "capo_observabilityadmin.types.is_replicated.IsReplicated"
    ]
    """<p> Indicates whether this telemetry rule is a replica that was created in this region through multi-region fan-out from the home region. Replicated rules cannot be directly updated or deleted in the spoke region. To modify a replicated rule, make changes in the home region. </p>"""
    region_statuses: NotRequired[
        "capo_observabilityadmin.types.region_statuses.RegionStatuses"
    ]
    """<p> A list of per-region replication statuses for the telemetry rule. Each entry indicates the replication status of the rule in a specific spoke region. This field is only present for rules created with multi-region scope. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTelemetryRuleOutput:
    out: GetTelemetryRuleOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuleName") is not None:
        out["rule_name"] = data["RuleName"]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    if data.get("CreatedTimeStamp") is not None:
        out["created_time_stamp"] = data["CreatedTimeStamp"]
    if data.get("LastUpdateTimeStamp") is not None:
        out["last_update_time_stamp"] = data["LastUpdateTimeStamp"]
    if data.get("TelemetryRule") is not None:
        import capo_observabilityadmin.types.telemetry_rule

        out["telemetry_rule"] = (
            capo_observabilityadmin.types.telemetry_rule._deserialize_json(
                data["TelemetryRule"]
            )
        )
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    if data.get("IsReplicated") is not None:
        out["is_replicated"] = data["IsReplicated"]
    if data.get("RegionStatuses") is not None:
        import capo_observabilityadmin.types.region_statuses

        out["region_statuses"] = (
            capo_observabilityadmin.types.region_statuses._deserialize_json(
                data["RegionStatuses"]
            )
        )
    return out
