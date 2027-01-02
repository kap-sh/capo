"""Generated from Smithy shape ``com.amazonaws.glue#GetCatalogImportStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_import_status


class GetCatalogImportStatusResponse(TypedDict, closed=True):
    import_status: NotRequired[
        "capo_glue.types.catalog_import_status.CatalogImportStatus"
    ]
    """<p>The status of the specified catalog migration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCatalogImportStatusResponse:
    out: GetCatalogImportStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImportStatus") is not None:
        import capo_glue.types.catalog_import_status

        out["import_status"] = (
            capo_glue.types.catalog_import_status._deserialize_aws_json_1_1(
                data["ImportStatus"]
            )
        )
    return out
