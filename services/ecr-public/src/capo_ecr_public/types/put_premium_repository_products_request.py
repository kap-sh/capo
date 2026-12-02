"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutPremiumRepositoryProductsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.marketplace_product_id_list
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name


class PutPremiumRepositoryProductsRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the premium repository to set the products for.</p>"""
    marketplace_products: (
        "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList"
    )
    """<p>The full list of Amazon Web Services Marketplace product IDs for the premium repository. This list replaces the existing list. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutPremiumRepositoryProductsRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.marketplace_product_id_list

    out["marketplaceProducts"] = (
        capo_ecr_public.types.marketplace_product_id_list.serialize_aws_json_1_1(
            value["marketplace_products"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutPremiumRepositoryProductsRequest:
    out: PutPremiumRepositoryProductsRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("marketplaceProducts") is not None:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplace_products"] = (
            capo_ecr_public.types.marketplace_product_id_list.deserialize_aws_json_1_1(
                data["marketplaceProducts"]
            )
        )
    else:
        out["marketplace_products"] = []
    return out
