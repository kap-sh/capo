"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TelemetryRuleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.telemetry_rule_summary

TelemetryRuleSummaries: TypeAlias = list[
    "capo_observabilityadmin.types.telemetry_rule_summary.TelemetryRuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TelemetryRuleSummaries:
    import capo_observabilityadmin.types.telemetry_rule_summary

    out: TelemetryRuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.telemetry_rule_summary._deserialize_json(item)
        )
    return out
