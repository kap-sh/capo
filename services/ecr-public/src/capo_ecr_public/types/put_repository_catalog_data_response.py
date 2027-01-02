"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutRepositoryCatalogDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_catalog_data


class PutRepositoryCatalogDataResponse(TypedDict, closed=True):
    catalog_data: NotRequired[
        "capo_ecr_public.types.repository_catalog_data.RepositoryCatalogData"
    ]
    """<p>The catalog data for the repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRepositoryCatalogDataResponse:
    out: PutRepositoryCatalogDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("catalogData") is not None:
        import capo_ecr_public.types.repository_catalog_data

        out["catalog_data"] = (
            capo_ecr_public.types.repository_catalog_data._deserialize_aws_json_1_1(
                data["catalogData"]
            )
        )
    return out
