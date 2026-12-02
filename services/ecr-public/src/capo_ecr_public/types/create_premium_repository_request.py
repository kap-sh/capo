"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CreatePremiumRepositoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.marketplace_product_id_list
    import capo_ecr_public.types.repository_catalog_data_input
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.tag_list


class CreatePremiumRepositoryRequest(TypedDict, closed=True):
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name to use for the premium repository. You can specify the name on its own (for example <code>nginx-web-app</code>) or prepend a namespace to group the repository into a category (for example <code>project-a/nginx-web-app</code>). You can give a premium repository the same name as a free repository in the same registry.</p>"""
    catalog_data: NotRequired[
        "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput"
    ]
    """<p>The details about the premium repository that are publicly visible in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's <code>AVAILABLE</code> and at least one of its Amazon Web Services Marketplace products is public.</p>"""
    marketplace_products: (
        "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList"
    )
    """<p>The list of Amazon Web Services Marketplace product IDs for the premium repository. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once.</p>"""
    tags: NotRequired["capo_ecr_public.types.tag_list.TagList"]
    """<p>The metadata that you apply to the premium repository to help categorize and organize your repositories. Each tag consists of a key and an optional value. You define both of them. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreatePremiumRepositoryRequest) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    if "catalog_data" in value:
        import capo_ecr_public.types.repository_catalog_data_input

        out["catalogData"] = (
            capo_ecr_public.types.repository_catalog_data_input.serialize_aws_json_1_1(
                value["catalog_data"]
            )
        )
    import capo_ecr_public.types.marketplace_product_id_list

    out["marketplaceProducts"] = (
        capo_ecr_public.types.marketplace_product_id_list.serialize_aws_json_1_1(
            value["marketplace_products"]
        )
    )
    if "tags" in value:
        import capo_ecr_public.types.tag_list

        out["tags"] = capo_ecr_public.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreatePremiumRepositoryRequest:
    out: CreatePremiumRepositoryRequest = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("catalogData") is not None:
        import capo_ecr_public.types.repository_catalog_data_input

        out["catalog_data"] = (
            capo_ecr_public.types.repository_catalog_data_input.deserialize_aws_json_1_1(
                data["catalogData"]
            )
        )
    if data.get("marketplaceProducts") is not None:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplace_products"] = (
            capo_ecr_public.types.marketplace_product_id_list.deserialize_aws_json_1_1(
                data["marketplaceProducts"]
            )
        )
    else:
        out["marketplace_products"] = []
    if data.get("tags") is not None:
        import capo_ecr_public.types.tag_list

        out["tags"] = capo_ecr_public.types.tag_list.deserialize_aws_json_1_1(
            data["tags"]
        )
    return out
