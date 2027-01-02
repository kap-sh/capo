"""Generated from Smithy shape ``com.amazonaws.glue#ImportCatalogToGlueRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string


class ImportCatalogToGlueRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the catalog to import. Currently, this should be the Amazon Web Services account ID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportCatalogToGlueRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    return out
