"""Generated from Smithy shape ``com.amazonaws.connect#DeleteDataTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_table_id
    import capo_connect.types.instance_id


class DeleteDataTableRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The unique identifier for the Amazon Connect instance.</p>"""
    data_table_id: "capo_connect.types.data_table_id.DataTableId"
    """<p>The unique identifier for the data table to delete. Must also accept the table ARN. Fails with an error if the version is provided and is not $LATEST.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDataTableRequest) -> dict:
    out: dict = {}
    return out
