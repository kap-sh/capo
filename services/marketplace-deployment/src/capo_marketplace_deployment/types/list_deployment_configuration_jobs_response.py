"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#ListDeploymentConfigurationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.deployment_configuration_job_summaries
    import capo_marketplace_deployment.types.deployment_configuration_next_token


class ListDeploymentConfigurationJobsResponse(TypedDict, closed=True):
    jobs: "capo_marketplace_deployment.types.deployment_configuration_job_summaries.DeploymentConfigurationJobSummaries"
    """<p>A list of deployment configuration job summaries, ordered from newest to oldest.</p>"""
    next_token: NotRequired[
        "capo_marketplace_deployment.types.deployment_configuration_next_token.DeploymentConfigurationNextToken"
    ]
    """<p>The token for the next page of results. This value is absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDeploymentConfigurationJobsResponse:
    out: ListDeploymentConfigurationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_job_summaries

        out["jobs"] = (
            capo_marketplace_deployment.types.deployment_configuration_job_summaries._deserialize_json(
                data["jobs"]
            )
        )
    else:
        out["jobs"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
