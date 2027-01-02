"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#IntegrationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.integration_summary

IntegrationSummaries: TypeAlias = list[
    "capo_observabilityadmin.types.integration_summary.IntegrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationSummaries:
    import capo_observabilityadmin.types.integration_summary

    out: IntegrationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.integration_summary._deserialize_json(item)
        )
    return out
