"""Generated from Smithy shape ``com.amazonaws.s3tables#IcebergPartitionSpec``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.iceberg_partition_field_list


class IcebergPartitionSpec(TypedDict, closed=True):
    fields: "capo_s3tables.types.iceberg_partition_field_list.IcebergPartitionFieldList"
    """<p>The list of partition fields that define how the table data is partitioned. Each field specifies a source field and a transform to apply. This field is required if <code>partitionSpec</code> is provided.</p>"""
    spec_id: NotRequired["int"]
    """<p>The unique identifier for this partition specification. If not specified, defaults to <code>0</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IcebergPartitionSpec) -> dict:
    out: dict = {}
    import capo_s3tables.types.iceberg_partition_field_list

    out["fields"] = capo_s3tables.types.iceberg_partition_field_list._serialize_json(
        value["fields"]
    )
    if "spec_id" in value:
        out["spec-id"] = value["spec_id"]
    return out
