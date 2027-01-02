"""Generated from Smithy shape ``com.amazonaws.glue#CreatePartitionIndexRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.partition_index


class CreatePartitionIndexRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The catalog ID where the table resides.</p>"""
    database_name: "capo_glue.types.name_string.NameString"
    """<p>Specifies the name of a database in which you want to create a partition index.</p>"""
    table_name: "capo_glue.types.name_string.NameString"
    """<p>Specifies the name of a table in which you want to create a partition index.</p>"""
    partition_index: "capo_glue.types.partition_index.PartitionIndex"
    """<p>Specifies a <code>PartitionIndex</code> structure to create a partition index in an existing table.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePartitionIndexRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    import capo_glue.types.partition_index

    out["PartitionIndex"] = capo_glue.types.partition_index._serialize_aws_json_1_1(
        value["partition_index"]
    )
    return out
