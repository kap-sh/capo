"""Generated from Smithy shape ``com.amazonaws.glue#UpdateDatabaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.database_input
    import capo_glue.types.name_string


class UpdateDatabaseRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which the metadata database resides. If none is provided, the Amazon Web Services account ID is used by default.</p>"""
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the database to update in the catalog. For Hive compatibility, this is folded to lowercase.</p>"""
    database_input: "capo_glue.types.database_input.DatabaseInput"
    """<p>A <code>DatabaseInput</code> object specifying the new definition of the metadata database in the catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateDatabaseRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["Name"] = value["name"]
    import capo_glue.types.database_input

    out["DatabaseInput"] = capo_glue.types.database_input._serialize_aws_json_1_1(
        value["database_input"]
    )
    return out
