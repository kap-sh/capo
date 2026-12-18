"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#StartDeploymentConfigurationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.catalog
    import capo_marketplace_deployment.types.client_token
    import capo_marketplace_deployment.types.delivery_option_type
    import capo_marketplace_deployment.types.deployment_configuration_detail
    import capo_marketplace_deployment.types.resource_id
    import capo_marketplace_deployment.types.tags_map


class StartDeploymentConfigurationJobRequest(TypedDict, closed=True):
    catalog: "capo_marketplace_deployment.types.catalog.Catalog"
    """<p>The catalog related to the request. Fixed value: <code>AWSMarketplace</code> </p>"""
    product_id: "capo_marketplace_deployment.types.resource_id.ResourceId"
    """<p>The ID of the AWS Marketplace product, for example <code>prod-1234567890abc</code>.</p>"""
    delivery_option_type: (
        "capo_marketplace_deployment.types.delivery_option_type.DeliveryOptionType"
    )
    """<p>The delivery option type of the deployment configuration.</p>"""
    configuration: "capo_marketplace_deployment.types.deployment_configuration_detail.DeploymentConfigurationDetail"
    """<p>The deployment configuration to publish.</p>"""
    tags: NotRequired["capo_marketplace_deployment.types.tags_map.TagsMap"]
    """<p>A map of key-value pairs, where each pair represents a tag to apply to the deployment configuration. Only the request that creates the deployment configuration can apply tags. If the deployment configuration already exists, a request that includes one or more tags fails with a <code>ValidationException</code>. To change tags on an existing deployment configuration, use <code>TagResource</code> and <code>UntagResource</code>.</p>"""
    client_token: NotRequired[
        "capo_marketplace_deployment.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same input, the service returns the original job instead of starting a new one. If you reuse a token with different input, the request fails with a <code>ConflictException</code>.</p> <note> <p>This field is not required if you're calling using an AWS SDK. Otherwise, a <code>clientToken</code> must be provided with the request.</p> </note>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartDeploymentConfigurationJobRequest) -> dict:
    out: dict = {}
    import capo_marketplace_deployment.types.deployment_configuration_detail

    out["configuration"] = (
        capo_marketplace_deployment.types.deployment_configuration_detail.serialize_json(
            value["configuration"]
        )
    )
    if "tags" in value:
        import capo_marketplace_deployment.types.tags_map

        out["tags"] = capo_marketplace_deployment.types.tags_map.serialize_json(
            value["tags"]
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> StartDeploymentConfigurationJobRequest:
    out: StartDeploymentConfigurationJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("productId") is not None:
        out["product_id"] = data["productId"]
    else:
        out["product_id"] = ""
    if data.get("deliveryOptionType") is not None:
        import capo_marketplace_deployment.types.delivery_option_type

        out["delivery_option_type"] = (
            capo_marketplace_deployment.types.delivery_option_type.deserialize_json(
                data["deliveryOptionType"]
            )
        )
    else:
        import typing

        out["delivery_option_type"] = typing.cast(
            "capo_marketplace_deployment.types.delivery_option_type.DeliveryOptionType",
            "",
        )
    if data.get("configuration") is not None:
        import capo_marketplace_deployment.types.deployment_configuration_detail

        out["configuration"] = (
            capo_marketplace_deployment.types.deployment_configuration_detail.deserialize_json(
                data["configuration"]
            )
        )
    else:
        out["configuration"] = {"$unknown": {"name": ""}}
    if data.get("tags") is not None:
        import capo_marketplace_deployment.types.tags_map

        out["tags"] = capo_marketplace_deployment.types.tags_map.deserialize_json(
            data["tags"]
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
