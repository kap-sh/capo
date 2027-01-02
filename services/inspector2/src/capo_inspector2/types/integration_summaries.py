"""Generated from Smithy shape ``com.amazonaws.inspector2#IntegrationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_integration_summary

IntegrationSummaries: TypeAlias = list[
    "capo_inspector2.types.code_security_integration_summary.CodeSecurityIntegrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationSummaries:
    import capo_inspector2.types.code_security_integration_summary

    out: IntegrationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.code_security_integration_summary._deserialize_json(
                item
            )
        )
    return out
