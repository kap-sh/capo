"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegrationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.integration_summary

IntegrationSummaryList: TypeAlias = list[
    "capo_securityagent.types.integration_summary.IntegrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegrationSummaryList:
    import capo_securityagent.types.integration_summary

    out: IntegrationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.integration_summary._deserialize_json(item))
    return out
