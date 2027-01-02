"""Generated from Smithy shape ``com.amazonaws.glue#GetCatalogResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog


class GetCatalogResponse(TypedDict, closed=True):
    catalog: NotRequired["capo_glue.types.catalog.Catalog"]
    """<p>A <code>Catalog</code> object. The definition of the specified catalog in the Glue Data Catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCatalogResponse:
    out: GetCatalogResponse = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        import capo_glue.types.catalog

        out["catalog"] = capo_glue.types.catalog._deserialize_aws_json_1_1(
            data["Catalog"]
        )
    return out
