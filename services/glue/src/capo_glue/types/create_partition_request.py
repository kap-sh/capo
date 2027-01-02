"""Generated from Smithy shape ``com.amazonaws.glue#CreatePartitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.partition_input


class CreatePartitionRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The Amazon Web Services account ID of the catalog in which the partition is to be created.</p>"""
    database_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the metadata database in which the partition is to be created.</p>"""
    table_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the metadata table in which the partition is to be created.</p>"""
    partition_input: "capo_glue.types.partition_input.PartitionInput"
    """<p>A <code>PartitionInput</code> structure defining the partition to be created.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePartitionRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    import capo_glue.types.partition_input

    out["PartitionInput"] = capo_glue.types.partition_input._serialize_aws_json_1_1(
        value["partition_input"]
    )
    return out
