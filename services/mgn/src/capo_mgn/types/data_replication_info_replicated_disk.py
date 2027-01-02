"""Generated from Smithy shape ``com.amazonaws.mgn#DataReplicationInfoReplicatedDisk``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.positive_integer


class DataReplicationInfoReplicatedDisk(TypedDict, closed=True):
    device_name: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>Request to query device name.</p>"""
    total_storage_bytes: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Request to query total amount of data replicated in bytes.</p>"""
    replicated_storage_bytes: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Request to query amount of data replicated in bytes.</p>"""
    rescanned_storage_bytes: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Request to query amount of data rescanned in bytes.</p>"""
    backlogged_storage_bytes: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Request to query data replication backlog size in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationInfoReplicatedDisk:
    out: DataReplicationInfoReplicatedDisk = {}  # type: ignore[typeddict-item]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    if data.get("totalStorageBytes") is not None:
        out["total_storage_bytes"] = data["totalStorageBytes"]
    else:
        out["total_storage_bytes"] = 0
    if data.get("replicatedStorageBytes") is not None:
        out["replicated_storage_bytes"] = data["replicatedStorageBytes"]
    else:
        out["replicated_storage_bytes"] = 0
    if data.get("rescannedStorageBytes") is not None:
        out["rescanned_storage_bytes"] = data["rescannedStorageBytes"]
    else:
        out["rescanned_storage_bytes"] = 0
    if data.get("backloggedStorageBytes") is not None:
        out["backlogged_storage_bytes"] = data["backloggedStorageBytes"]
    else:
        out["backlogged_storage_bytes"] = 0
    return out
