"""Generated from Smithy shape ``com.amazonaws.outposts#CapacityTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_id
    import capo_outposts.types.capacity_task_id
    import capo_outposts.types.capacity_task_status
    import capo_outposts.types.iso8601_timestamp
    import capo_outposts.types.order_id
    import capo_outposts.types.outpost_id


class CapacityTaskSummary(TypedDict, closed=True):
    capacity_task_id: NotRequired["capo_outposts.types.capacity_task_id.CapacityTaskId"]
    """<p>The ID of the specified capacity task.</p>"""
    outpost_id: NotRequired["capo_outposts.types.outpost_id.OutpostId"]
    """<p>The ID of the Outpost associated with the specified capacity task.</p>"""
    order_id: NotRequired["capo_outposts.types.order_id.OrderId"]
    """<p>The ID of the Amazon Web Services Outposts order of the host associated with the capacity task.</p>"""
    asset_id: NotRequired["capo_outposts.types.asset_id.AssetId"]
    """<p>The ID of the asset. An Outpost asset can be a single server within an Outposts rack or an Outposts server configuration.</p>"""
    capacity_task_status: NotRequired[
        "capo_outposts.types.capacity_task_status.CapacityTaskStatus"
    ]
    """<p>The status of the capacity task.</p>"""
    creation_date: NotRequired["capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"]
    """<p>The date that the specified capacity task was created.</p>"""
    completion_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>The date that the specified capacity task successfully ran.</p>"""
    last_modified_date: NotRequired[
        "capo_outposts.types.iso8601_timestamp.ISO8601Timestamp"
    ]
    """<p>The date that the specified capacity was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapacityTaskSummary:
    out: CapacityTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("CapacityTaskId") is not None:
        out["capacity_task_id"] = data["CapacityTaskId"]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OrderId") is not None:
        out["order_id"] = data["OrderId"]
    if data.get("AssetId") is not None:
        out["asset_id"] = data["AssetId"]
    if data.get("CapacityTaskStatus") is not None:
        import capo_outposts.types.capacity_task_status

        out["capacity_task_status"] = (
            capo_outposts.types.capacity_task_status._deserialize_json(
                data["CapacityTaskStatus"]
            )
        )
    if data.get("CreationDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["creation_date"] = capo_outposts.types.iso8601_timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("CompletionDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["completion_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["CompletionDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_outposts.types.iso8601_timestamp

        out["last_modified_date"] = (
            capo_outposts.types.iso8601_timestamp._deserialize_json(
                data["LastModifiedDate"]
            )
        )
    return out
