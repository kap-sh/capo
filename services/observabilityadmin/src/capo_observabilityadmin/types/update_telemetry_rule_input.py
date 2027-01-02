"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#UpdateTelemetryRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.rule_identifier
    import capo_observabilityadmin.types.telemetry_rule


class UpdateTelemetryRuleInput(TypedDict, closed=True):
    rule_identifier: "capo_observabilityadmin.types.rule_identifier.RuleIdentifier"
    """<p> The identifier (name or ARN) of the telemetry rule to update. </p>"""
    rule: "capo_observabilityadmin.types.telemetry_rule.TelemetryRule"
    """<p> The new configuration details for the telemetry rule. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTelemetryRuleInput) -> dict:
    out: dict = {}
    out["RuleIdentifier"] = value["rule_identifier"]
    import capo_observabilityadmin.types.telemetry_rule

    out["Rule"] = capo_observabilityadmin.types.telemetry_rule._serialize_json(
        value["rule"]
    )
    return out
