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
def serialize_aws_json_1_1(value: CreatePremiumRepositoryResponse) -> dict:
    out: dict = {}
    if "premium_repository" in value:
        import capo_ecr_public.types.premium_repository

        out["premiumRepository"] = (
            capo_ecr_public.types.premium_repository.serialize_aws_json_1_1(
                value["premium_repository"]
            )
        )
    if "catalog_data" in value:
        import capo_ecr_public.types.repository_catalog_data

        out["catalogData"] = (
            capo_ecr_public.types.repository_catalog_data.serialize_aws_json_1_1(
                value["catalog_data"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreatePremiumRepositoryResponse:
    out: CreatePremiumRepositoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("premiumRepository") is not None:
        import capo_ecr_public.types.premium_repository

        out["premium_repository"] = (
            capo_ecr_public.types.premium_repository.deserialize_aws_json_1_1(
                data["premiumRepository"]
            )
        )
    if data.get("catalogData") is not None:
        import capo_ecr_public.types.repository_catalog_data

        out["catalog_data"] = (
            capo_ecr_public.types.repository_catalog_data.deserialize_aws_json_1_1(
                data["catalogData"]
            )
        )
    return out
