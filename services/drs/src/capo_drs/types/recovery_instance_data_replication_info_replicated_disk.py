"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDataReplicationInfoReplicatedDisk``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string
    import capo_drs.types.positive_integer


class RecoveryInstanceDataReplicationInfoReplicatedDisk(TypedDict, closed=True):
    device_name: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The name of the device.</p>"""
    total_storage_bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The total amount of data to be replicated in bytes.</p>"""
    replicated_storage_bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The amount of data replicated so far in bytes.</p>"""
    rescanned_storage_bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The amount of data to be rescanned in bytes.</p>"""
    backlogged_storage_bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The size of the replication backlog in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstanceDataReplicationInfoReplicatedDisk:
    out: RecoveryInstanceDataReplicationInfoReplicatedDisk = {}  # type: ignore[typeddict-item]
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
