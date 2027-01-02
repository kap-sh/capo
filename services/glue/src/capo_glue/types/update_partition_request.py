"""Generated from Smithy shape ``com.amazonaws.glue#UpdatePartitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.bounded_partition_value_list
    import capo_glue.types.catalog_id_string
    import capo_glue.types.name_string
    import capo_glue.types.partition_input


class UpdatePartitionRequest(TypedDict, closed=True):
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog where the partition to be updated resides. If none is provided, the Amazon Web Services account ID is used by default.</p>"""
    database_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the catalog database in which the table in question resides.</p>"""
    table_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the table in which the partition to be updated is located.</p>"""
    partition_value_list: (
        "capo_glue.types.bounded_partition_value_list.BoundedPartitionValueList"
    )
    """<p>List of partition key values that define the partition to update.</p>"""
    partition_input: "capo_glue.types.partition_input.PartitionInput"
    """<p>The new partition object to update the partition to.</p> <p>The <code>Values</code> property can't be changed. If you want to change the partition key values for a partition, delete and recreate the partition.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdatePartitionRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    import capo_glue.types.bounded_partition_value_list

    out["PartitionValueList"] = (
        capo_glue.types.bounded_partition_value_list._serialize_aws_json_1_1(
            value["partition_value_list"]
        )
    )
    import capo_glue.types.partition_input

    out["PartitionInput"] = capo_glue.types.partition_input._serialize_aws_json_1_1(
        value["partition_input"]
    )
    return out
