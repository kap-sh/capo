"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutPremiumRepositoryCatalogDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_catalog_data_input
    import capo_ecr_public.types.repository_name


class PutPremiumRepositoryCatalogDataRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the premium repository to create or update the catalog data for.</p>"""
    catalog_data: (
        "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput"
    )
    """<p>An object that contains the catalog data to update for the premium repository. Fields that you leave out aren't changed. To remove the logo, specify an empty <code>logoImageBlob</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutPremiumRepositoryCatalogDataRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.repository_catalog_data_input

    out["catalogData"] = (
        capo_ecr_public.types.repository_catalog_data_input.serialize_aws_json_1_1(
            value["catalog_data"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutPremiumRepositoryCatalogDataRequest:
    out: PutPremiumRepositoryCatalogDataRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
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
    else:
        raise DeserializationError(
            "PutPremiumRepositoryCatalogDataRequest.catalog_data required"
        )
    return out
