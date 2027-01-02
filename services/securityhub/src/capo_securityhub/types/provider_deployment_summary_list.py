"""Generated from Smithy shape ``com.amazonaws.securityhub#ProviderDeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.provider_deployment_summary

ProviderDeploymentSummaryList: TypeAlias = list[
    "capo_securityhub.types.provider_deployment_summary.ProviderDeploymentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProviderDeploymentSummaryList:
    import capo_securityhub.types.provider_deployment_summary

    out: ProviderDeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.provider_deployment_summary._deserialize_json(item)
        )
    return out
