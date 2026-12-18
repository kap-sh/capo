"""Generated from Smithy shape ``com.amazonaws.deadline#GetStorageProfileForQueueRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.queue_id
    import capo_deadline.types.storage_profile_id


class GetStorageProfileForQueueRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID for the queue in storage profile."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID the queue in the storage profile."""
    storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId"
    """The storage profile ID for the storage profile in the queue."""


# --- restJson1 ser/de ---
def serialize_json(value: GetStorageProfileForQueueRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetStorageProfileForQueueRequest:
    out: GetStorageProfileForQueueRequest = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("queueId") is not None:
        out["queue_id"] = data["queueId"]
    else:
        out["queue_id"] = ""
    if data.get("storageProfileId") is not None:
        out["storage_profile_id"] = data["storageProfileId"]
    else:
        out["storage_profile_id"] = ""
    return out
