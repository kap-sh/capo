"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CreatePremiumRepositoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.premium_repository
    import capo_ecr_public.types.repository_catalog_data


class CreatePremiumRepositoryResponse(TypedDict, closed=True):
    premium_repository: NotRequired[
        "capo_ecr_public.types.premium_repository.PremiumRepository"
    ]
    """<p>The premium repository that was created.</p>"""
    catalog_data: NotRequired[
        "capo_ecr_public.types.repository_catalog_data.RepositoryCatalogData"
    ]
    """<p>The catalog data for the premium repository that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePremiumRepositoryResponse:
    out: CreatePremiumRepositoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("premiumRepository") is not None:
        import capo_ecr_public.types.premium_repository

        out["premium_repository"] = (
            capo_ecr_public.types.premium_repository._deserialize_aws_json_1_1(
                data["premiumRepository"]
            )
        )
    if data.get("catalogData") is not None:
        import capo_ecr_public.types.repository_catalog_data

        out["catalog_data"] = (
            capo_ecr_public.types.repository_catalog_data._deserialize_aws_json_1_1(
                data["catalogData"]
            )
        )
    return out
