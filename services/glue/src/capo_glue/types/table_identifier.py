"""Generated from Smithy shape ``com.amazonaws.glue#TableIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string


class TableIdentifier(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog in which the table resides.</p>"""
    database_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the catalog database that contains the target table.</p>"""
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the target table.</p>"""
    region: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Region of the target table.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TableIdentifier) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    if "database_name" in value:
        out["DatabaseName"] = value["database_name"]
    if "name" in value:
        out["Name"] = value["name"]
    if "region" in value:
        out["Region"] = value["region"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TableIdentifier:
    out: TableIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    return out
