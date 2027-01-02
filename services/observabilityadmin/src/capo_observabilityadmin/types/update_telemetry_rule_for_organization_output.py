"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#UpdateTelemetryRuleForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn


class UpdateTelemetryRuleForOrganizationOutput(TypedDict, closed=True):
    rule_arn: NotRequired["capo_observabilityadmin.types.resource_arn.ResourceArn"]
    """<p> The Amazon Resource Name (ARN) of the updated organization telemetry rule. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTelemetryRuleForOrganizationOutput:
    out: UpdateTelemetryRuleForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    return out
