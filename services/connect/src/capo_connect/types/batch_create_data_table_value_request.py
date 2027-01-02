"""Generated from Smithy shape ``com.amazonaws.connect#BatchCreateDataTableValueRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_table_id
    import capo_connect.types.data_table_value_list
    import capo_connect.types.instance_id


class BatchCreateDataTableValueRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The unique identifier for the Amazon Connect instance.</p>"""
    data_table_id: "capo_connect.types.data_table_id.DataTableId"
    """<p>The unique identifier for the data table. Must also accept the table ARN with or without a version alias. If no alias is provided, the default behavior is identical to providing the $LATEST alias.</p>"""
    values: "capo_connect.types.data_table_value_list.DataTableValueList"
    """<p>A list of values to create. Each value must specify the attribute name and optionally primary values if the table has primary attributes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchCreateDataTableValueRequest) -> dict:
    out: dict = {}
    import capo_connect.types.data_table_value_list

    out["Values"] = capo_connect.types.data_table_value_list._serialize_json(
        value["values"]
    )
    return out
