"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PutRegistryCatalogDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_catalog_data


class PutRegistryCatalogDataResponse(TypedDict, closed=True):
    registry_catalog_data: (
        "capo_ecr_public.types.registry_catalog_data.RegistryCatalogData"
    )
    """<p>The catalog data for the public registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRegistryCatalogDataResponse:
    out: PutRegistryCatalogDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryCatalogData") is not None:
        import capo_ecr_public.types.registry_catalog_data

        out["registry_catalog_data"] = (
            capo_ecr_public.types.registry_catalog_data._deserialize_aws_json_1_1(
                data["registryCatalogData"]
            )
        )
    else:
        raise DeserializationError(
            "PutRegistryCatalogDataResponse.registry_catalog_data required"
        )
    return out
