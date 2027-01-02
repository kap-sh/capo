"""Generated from Smithy shape ``com.amazonaws.glue#GetDataCatalogEncryptionSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_catalog_encryption_settings


class GetDataCatalogEncryptionSettingsResponse(TypedDict, closed=True):
    data_catalog_encryption_settings: NotRequired[
        "capo_glue.types.data_catalog_encryption_settings.DataCatalogEncryptionSettings"
    ]
    """<p>The requested security configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataCatalogEncryptionSettingsResponse:
    out: GetDataCatalogEncryptionSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataCatalogEncryptionSettings") is not None:
        import capo_glue.types.data_catalog_encryption_settings

        out["data_catalog_encryption_settings"] = (
            capo_glue.types.data_catalog_encryption_settings._deserialize_aws_json_1_1(
                data["DataCatalogEncryptionSettings"]
            )
        )
    return out
