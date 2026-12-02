"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DeploymentConfigurationJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.deployment_configuration_job_summary

DeploymentConfigurationJobSummaries: TypeAlias = list[
    "capo_marketplace_deployment.types.deployment_configuration_job_summary.DeploymentConfigurationJobSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentConfigurationJobSummaries) -> list:
    import capo_marketplace_deployment.types.deployment_configuration_job_summary

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_deployment.types.deployment_configuration_job_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> DeploymentConfigurationJobSummaries:
    import capo_marketplace_deployment.types.deployment_configuration_job_summary

    out: DeploymentConfigurationJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_deployment.types.deployment_configuration_job_summary.deserialize_json(
                item
            )
        )
    return out
