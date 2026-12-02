"""Generated from Smithy shape ``com.amazonaws.athena#GetDataCatalogOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.data_catalog


class GetDataCatalogOutput(TypedDict, closed=True):
    data_catalog: NotRequired["capo_athena.types.data_catalog.DataCatalog"]
    """<p>The data catalog returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDataCatalogOutput) -> dict:
    out: dict = {}
    if "data_catalog" in value:
        import capo_athena.types.data_catalog

        out["DataCatalog"] = capo_athena.types.data_catalog.serialize_json(
            value["data_catalog"]
        )
    return out


def deserialize_json(data: dict) -> GetDataCatalogOutput:
    out: GetDataCatalogOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataCatalog") is not None:
        import capo_athena.types.data_catalog

        out["data_catalog"] = capo_athena.types.data_catalog.deserialize_json(
            data["DataCatalog"]
        )
    return out
