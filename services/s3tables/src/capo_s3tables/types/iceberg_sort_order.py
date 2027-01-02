"""Generated from Smithy shape ``com.amazonaws.s3tables#IcebergSortOrder``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.iceberg_sort_field_list


class IcebergSortOrder(TypedDict, closed=True):
    order_id: "int"
    """<p>The ID of the sort order. Use <code>1</code> for a new sort order. Apache Iceberg uses the ID to track changes to a table's sort order.</p>"""
    fields: "capo_s3tables.types.iceberg_sort_field_list.IcebergSortFieldList"
    """<p>The sort fields that define how data is sorted within files. Each field specifies a source field, sort direction, and null ordering. A sort order for a migration can have at most five fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IcebergSortOrder) -> dict:
    out: dict = {}
    out["order-id"] = value["order_id"]
    import capo_s3tables.types.iceberg_sort_field_list

    out["fields"] = capo_s3tables.types.iceberg_sort_field_list._serialize_json(
        value["fields"]
    )
    return out
