"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetDataCellsFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.name_string


class GetDataCellsFilterRequest(TypedDict, closed=True):
    table_catalog_id: "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    """<p>The ID of the catalog to which the table belongs.</p>"""
    database_name: "capo_lakeformation.types.name_string.NameString"
    """<p>A database in the Glue Data Catalog.</p>"""
    table_name: "capo_lakeformation.types.name_string.NameString"
    """<p>A table in the database.</p>"""
    name: "capo_lakeformation.types.name_string.NameString"
    """<p>The name given by the user to the data filter cell.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataCellsFilterRequest) -> dict:
    out: dict = {}
    out["TableCatalogId"] = value["table_catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    out["Name"] = value["name"]
    return out
