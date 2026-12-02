"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutPremiumRepositoryProductsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.marketplace_product_id_list
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name


class PutPremiumRepositoryProductsResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry ID that's associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The premium repository name that's associated with the request.</p>"""
    marketplace_products: NotRequired[
        "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList"
    ]
    """<p>The list of Amazon Web Services Marketplace product IDs that's now set on the premium repository.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutPremiumRepositoryProductsResponse) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "marketplace_products" in value:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplaceProducts"] = (
            capo_ecr_public.types.marketplace_product_id_list.serialize_aws_json_1_1(
                value["marketplace_products"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutPremiumRepositoryProductsResponse:
    out: PutPremiumRepositoryProductsResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("marketplaceProducts") is not None:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplace_products"] = (
            capo_ecr_public.types.marketplace_product_id_list.deserialize_aws_json_1_1(
                data["marketplaceProducts"]
            )
        )
    return out
