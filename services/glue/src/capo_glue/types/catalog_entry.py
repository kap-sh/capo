"""Generated from Smithy shape ``com.amazonaws.glue#CatalogEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class CatalogEntry(TypedDict, closed=True):
    database_name: "capo_glue.types.name_string.NameString"
    """<p>The database in which the table metadata resides.</p>"""
    table_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the table in question.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogEntry) -> dict:
    out: dict = {}
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    return out
