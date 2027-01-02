"""Generated from Smithy shape ``com.amazonaws.athena#DeleteDataCatalogOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.data_catalog


class DeleteDataCatalogOutput(TypedDict, closed=True):
    data_catalog: NotRequired["capo_athena.types.data_catalog.DataCatalog"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteDataCatalogOutput:
    out: DeleteDataCatalogOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataCatalog") is not None:
        import capo_athena.types.data_catalog

        out["data_catalog"] = capo_athena.types.data_catalog._deserialize_json(
            data["DataCatalog"]
        )
    return out
