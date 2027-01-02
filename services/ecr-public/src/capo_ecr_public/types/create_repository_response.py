"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CreateRepositoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.repository
    import capo_ecr_public.types.repository_catalog_data


class CreateRepositoryResponse(TypedDict, closed=True):
    repository: NotRequired["capo_ecr_public.types.repository.Repository"]
    """<p>The repository that was created.</p>"""
    catalog_data: NotRequired[
        "capo_ecr_public.types.repository_catalog_data.RepositoryCatalogData"
    ]
    """<p>The catalog data for the repository that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRepositoryResponse:
    out: CreateRepositoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_ecr_public.types.repository

        out["repository"] = capo_ecr_public.types.repository._deserialize_aws_json_1_1(
            data["repository"]
        )
    if data.get("catalogData") is not None:
        import capo_ecr_public.types.repository_catalog_data

        out["catalog_data"] = (
            capo_ecr_public.types.repository_catalog_data._deserialize_aws_json_1_1(
                data["catalogData"]
            )
        )
    return out
