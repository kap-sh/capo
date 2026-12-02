"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.marketplace_product_id
    import capo_ecr_public.types.registry_alias_name
    import capo_ecr_public.types.registry_display_name
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_state
    import capo_ecr_public.types.url


class EntitledRepository(TypedDict, closed=True):
    registry_alias: NotRequired[
        "capo_ecr_public.types.registry_alias_name.RegistryAliasName"
    ]
    """<p>The registry alias of the publisher that owns the premium repository.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the premium repository.</p>"""
    repository_arn: NotRequired["capo_ecr_public.types.arn.Arn"]
    """<p>The ARN of the premium repository. This ARN doesn't contain an account ID. It has the format <code>arn:aws:ecr-public:::entitled-repository/registry-alias/repository-name</code>.</p>"""
    repository_uri: NotRequired["capo_ecr_public.types.url.Url"]
    """<p>The URI of the premium repository. Use this URI to pull images from the repository.</p>"""
    state: NotRequired["capo_ecr_public.types.repository_state.RepositoryState"]
    """<p>The state of the premium repository. Valid values:</p> <ul> <li> <p> <code>AVAILABLE</code>: The repository is shown in the Amazon ECR Public Gallery, and you can pull from it.</p> </li> <li> <p> <code>HIDDEN</code>: The repository isn't shown in the Amazon ECR Public Gallery, but because you have an active entitlement, you can still pull from it.</p> </li> </ul>"""
    entitled_via_product_id: NotRequired[
        "capo_ecr_public.types.marketplace_product_id.MarketplaceProductId"
    ]
    """<p>The ID of the Amazon Web Services Marketplace product that gives you access to the premium repository.</p>"""
    registry_display_name: NotRequired[
        "capo_ecr_public.types.registry_display_name.RegistryDisplayName"
    ]
    """<p>The display name of the publisher's registry. This value can be empty.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EntitledRepository) -> dict:
    out: dict = {}
    if "registry_alias" in value:
        out["registryAlias"] = value["registry_alias"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_arn" in value:
        out["repositoryArn"] = value["repository_arn"]
    if "repository_uri" in value:
        out["repositoryUri"] = value["repository_uri"]
    if "state" in value:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.serialize_aws_json_1_1(
            value["state"]
        )
    if "entitled_via_product_id" in value:
        out["entitledViaProductId"] = value["entitled_via_product_id"]
    if "registry_display_name" in value:
        out["registryDisplayName"] = value["registry_display_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> EntitledRepository:
    out: EntitledRepository = {}  # type: ignore[typeddict-item]
    if data.get("registryAlias") is not None:
        out["registry_alias"] = data["registryAlias"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryArn") is not None:
        out["repository_arn"] = data["repositoryArn"]
    if data.get("repositoryUri") is not None:
        out["repository_uri"] = data["repositoryUri"]
    if data.get("state") is not None:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.deserialize_aws_json_1_1(
            data["state"]
        )
    if data.get("entitledViaProductId") is not None:
        out["entitled_via_product_id"] = data["entitledViaProductId"]
    if data.get("registryDisplayName") is not None:
        out["registry_display_name"] = data["registryDisplayName"]
    return out
