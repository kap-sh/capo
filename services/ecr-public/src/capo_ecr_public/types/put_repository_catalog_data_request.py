"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutRepositoryCatalogDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_catalog_data_input
    import capo_ecr_public.types.repository_name


class PutRepositoryCatalogDataRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry the repository is in. If you do not specify a registry, the default public registry is assumed.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository to create or update the catalog data for.</p>"""
    catalog_data: (
        "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput"
    )
    """<p>An object containing the catalog data for a repository. This data is publicly visible in the Amazon ECR Public Gallery.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutRepositoryCatalogDataRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.repository_catalog_data_input

    out["catalogData"] = (
        capo_ecr_public.types.repository_catalog_data_input._serialize_aws_json_1_1(
            value["catalog_data"]
        )
    )
    return out
