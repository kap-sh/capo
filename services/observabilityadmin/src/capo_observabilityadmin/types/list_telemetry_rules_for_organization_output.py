"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListTelemetryRulesForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.next_token
    import capo_observabilityadmin.types.telemetry_rule_summaries


class ListTelemetryRulesForOrganizationOutput(TypedDict, closed=True):
    telemetry_rule_summaries: NotRequired[
        "capo_observabilityadmin.types.telemetry_rule_summaries.TelemetryRuleSummaries"
    ]
    """<p> A list of organization telemetry rule summaries. </p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p> A token to resume pagination of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTelemetryRulesForOrganizationOutput:
    out: ListTelemetryRulesForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TelemetryRuleSummaries") is not None:
        import capo_observabilityadmin.types.telemetry_rule_summaries

        out["telemetry_rule_summaries"] = (
            capo_observabilityadmin.types.telemetry_rule_summaries._deserialize_json(
                data["TelemetryRuleSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
