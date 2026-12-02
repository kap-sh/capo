"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#GetDeploymentConfigurationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.catalog
    import capo_marketplace_deployment.types.delivery_option_type
    import capo_marketplace_deployment.types.deployment_configuration_job_id
    import capo_marketplace_deployment.types.resource_id


class GetDeploymentConfigurationJobRequest(TypedDict, closed=True):
    catalog: "capo_marketplace_deployment.types.catalog.Catalog"
    """<p>The catalog related to the request. Fixed value: <code>AWSMarketplace</code> </p>"""
    product_id: "capo_marketplace_deployment.types.resource_id.ResourceId"
    """<p>The ID of the AWS Marketplace product, for example <code>prod-1234567890abc</code>.</p>"""
    delivery_option_type: (
        "capo_marketplace_deployment.types.delivery_option_type.DeliveryOptionType"
    )
    """<p>The delivery option type of the deployment configuration.</p>"""
    job_id: "capo_marketplace_deployment.types.deployment_configuration_job_id.DeploymentConfigurationJobId"
    """<p>The unique identifier of the deployment configuration job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeploymentConfigurationJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeploymentConfigurationJobRequest:
    out: GetDeploymentConfigurationJobRequest = {}  # type: ignore[typeddict-item]
    return out
