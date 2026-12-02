"""Generated from Smithy shape ``com.amazonaws.athena#CreateDataCatalogOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.data_catalog


class CreateDataCatalogOutput(TypedDict, closed=True):
    data_catalog: NotRequired["capo_athena.types.data_catalog.DataCatalog"]


# --- restJson1 ser/de ---
def serialize_json(value: CreateDataCatalogOutput) -> dict:
    out: dict = {}
    if "data_catalog" in value:
        import capo_athena.types.data_catalog

        out["DataCatalog"] = capo_athena.types.data_catalog.serialize_json(
            value["data_catalog"]
        )
    return out


def deserialize_json(data: dict) -> CreateDataCatalogOutput:
    out: CreateDataCatalogOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataCatalog") is not None:
        import capo_athena.types.data_catalog

        out["data_catalog"] = capo_athena.types.data_catalog.deserialize_json(
            data["DataCatalog"]
        )
    return out
