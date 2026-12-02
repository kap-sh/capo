"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#ListDeploymentConfigurationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.catalog
    import capo_marketplace_deployment.types.delivery_option_type
    import capo_marketplace_deployment.types.deployment_configuration_max_results
    import capo_marketplace_deployment.types.deployment_configuration_next_token
    import capo_marketplace_deployment.types.resource_id


class ListDeploymentConfigurationJobsRequest(TypedDict, closed=True):
    catalog: "capo_marketplace_deployment.types.catalog.Catalog"
    """<p>The catalog related to the request. Fixed value: <code>AWSMarketplace</code> </p>"""
    product_id: "capo_marketplace_deployment.types.resource_id.ResourceId"
    """<p>The ID of the AWS Marketplace product, for example <code>prod-1234567890abc</code>.</p>"""
    delivery_option_type: (
        "capo_marketplace_deployment.types.delivery_option_type.DeliveryOptionType"
    )
    """<p>The delivery option type of the deployment configuration.</p>"""
    max_results: NotRequired[
        "capo_marketplace_deployment.types.deployment_configuration_max_results.DeploymentConfigurationMaxResults"
    ]
    """<p>The maximum number of jobs to return in a single page. Valid values are 1 through 100. The default is 20.</p>"""
    next_token: NotRequired[
        "capo_marketplace_deployment.types.deployment_configuration_next_token.DeploymentConfigurationNextToken"
    ]
    """<p>The token for the next page of results. Use the value returned in the previous response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDeploymentConfigurationJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDeploymentConfigurationJobsRequest:
    out: ListDeploymentConfigurationJobsRequest = {}  # type: ignore[typeddict-item]
    return out
