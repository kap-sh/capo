"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PremiumRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.associated_repository_list
    import capo_ecr_public.types.creation_timestamp
    import capo_ecr_public.types.marketplace_product_id_list
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_state
    import capo_ecr_public.types.url


class PremiumRepository(TypedDict, closed=True):
    repository_arn: NotRequired["capo_ecr_public.types.arn.Arn"]
    """<p>The ARN for the premium repository. The ARN has the format <code>arn:aws:ecr-public::012345678910:premium-repository/repository-name</code>.</p>"""
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the premium repository.</p>"""
    repository_uri: NotRequired["capo_ecr_public.types.url.Url"]
    """<p>The URI of the premium repository. You can use this URI for image <code>push</code> and <code>pull</code> operations.</p>"""
    created_at: NotRequired[
        "capo_ecr_public.types.creation_timestamp.CreationTimestamp"
    ]
    """<p>The date and time, in JavaScript date format, when the premium repository was created.</p>"""
    marketplace_products: NotRequired[
        "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList"
    ]
    """<p>The Amazon Web Services Marketplace product IDs for the premium repository.</p>"""
    associated_repositories: NotRequired[
        "capo_ecr_public.types.associated_repository_list.AssociatedRepositoryList"
    ]
    """<p>The repositories that are associated with the premium repository.</p>"""
    state: NotRequired["capo_ecr_public.types.repository_state.RepositoryState"]
    """<p>The state of the premium repository. A premium repository in the <code>DRAFT</code> state is only accessible to you. A premium repository in the <code>AVAILABLE</code> state is listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public. A premium repository in the <code>HIDDEN</code> state isn't listed in the Amazon ECR Public Gallery, but buyers with an active entitlement can still pull from it.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PremiumRepository) -> dict:
    out: dict = {}
    if "repository_arn" in value:
        out["repositoryArn"] = value["repository_arn"]
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_uri" in value:
        out["repositoryUri"] = value["repository_uri"]
    if "created_at" in value:
        import capo_ecr_public.types.creation_timestamp

        out["createdAt"] = (
            capo_ecr_public.types.creation_timestamp.serialize_aws_json_1_1(
                value["created_at"]
            )
        )
    if "marketplace_products" in value:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplaceProducts"] = (
            capo_ecr_public.types.marketplace_product_id_list.serialize_aws_json_1_1(
                value["marketplace_products"]
            )
        )
    if "associated_repositories" in value:
        import capo_ecr_public.types.associated_repository_list

        out["associatedRepositories"] = (
            capo_ecr_public.types.associated_repository_list.serialize_aws_json_1_1(
                value["associated_repositories"]
            )
        )
    if "state" in value:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.serialize_aws_json_1_1(
            value["state"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PremiumRepository:
    out: PremiumRepository = {}  # type: ignore[typeddict-item]
    if data.get("repositoryArn") is not None:
        out["repository_arn"] = data["repositoryArn"]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryUri") is not None:
        out["repository_uri"] = data["repositoryUri"]
    if data.get("createdAt") is not None:
        import capo_ecr_public.types.creation_timestamp

        out["created_at"] = (
            capo_ecr_public.types.creation_timestamp.deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("marketplaceProducts") is not None:
        import capo_ecr_public.types.marketplace_product_id_list

        out["marketplace_products"] = (
            capo_ecr_public.types.marketplace_product_id_list.deserialize_aws_json_1_1(
                data["marketplaceProducts"]
            )
        )
    if data.get("associatedRepositories") is not None:
        import capo_ecr_public.types.associated_repository_list

        out["associated_repositories"] = (
            capo_ecr_public.types.associated_repository_list.deserialize_aws_json_1_1(
                data["associatedRepositories"]
            )
        )
    if data.get("state") is not None:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.deserialize_aws_json_1_1(
            data["state"]
        )
    return out
