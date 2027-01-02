"""Generated from Smithy shape ``com.amazonaws.glue#UpdateIcebergTableInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_table_update_list


class UpdateIcebergTableInput(TypedDict, closed=True):
    updates: "capo_glue.types.iceberg_table_update_list.IcebergTableUpdateList"
    """<p>The list of table update operations that specify the changes to be made to the Iceberg table, including schema modifications, partition specifications, and table properties.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateIcebergTableInput) -> dict:
    out: dict = {}
    import capo_glue.types.iceberg_table_update_list

    out["Updates"] = capo_glue.types.iceberg_table_update_list._serialize_aws_json_1_1(
        value["updates"]
    )
    return out
