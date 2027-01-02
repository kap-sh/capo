"""Generated from Smithy shape ``com.amazonaws.connect#QueueSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.queue_id
    import capo_connect.types.queue_name
    import capo_connect.types.queue_type
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class QueueSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The identifier of the queue.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the queue.</p>"""
    name: NotRequired["capo_connect.types.queue_name.QueueName"]
    """<p>The name of the queue.</p>"""
    queue_type: NotRequired["capo_connect.types.queue_type.QueueType"]
    """<p>The type of queue.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueueSummary:
    out: QueueSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("QueueType") is not None:
        import capo_connect.types.queue_type

        out["queue_type"] = capo_connect.types.queue_type._deserialize_json(
            data["QueueType"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
