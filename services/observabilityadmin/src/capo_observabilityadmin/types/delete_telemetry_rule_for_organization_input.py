"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#DeleteTelemetryRuleForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.rule_identifier


class DeleteTelemetryRuleForOrganizationInput(TypedDict, closed=True):
    rule_identifier: "capo_observabilityadmin.types.rule_identifier.RuleIdentifier"
    """<p> The identifier (name or ARN) of the organization telemetry rule to delete. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTelemetryRuleForOrganizationInput) -> dict:
    out: dict = {}
    out["RuleIdentifier"] = value["rule_identifier"]
    return out
