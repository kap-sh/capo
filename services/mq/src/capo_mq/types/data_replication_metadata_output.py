"""Generated from Smithy shape ``com.amazonaws.mq#DataReplicationMetadataOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string
    import capo_mq.types.data_replication_counterpart


class DataReplicationMetadataOutput(TypedDict, closed=True):
    data_replication_counterpart: NotRequired[
        "capo_mq.types.data_replication_counterpart.DataReplicationCounterpart"
    ]
    """<p>Describes the replica/primary broker. Only returned if this broker is currently set as a primary or replica in the broker's dataReplicationRole property.</p>"""
    data_replication_role: NotRequired["capo_mq.types.__string.__string"]
    """<p>Defines the role of this broker in a data replication pair. When a replica broker is promoted to primary, this role is interchanged.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReplicationMetadataOutput:
    out: DataReplicationMetadataOutput = {}  # type: ignore[typeddict-item]
    if data.get("dataReplicationCounterpart") is not None:
        import capo_mq.types.data_replication_counterpart

        out["data_replication_counterpart"] = (
            capo_mq.types.data_replication_counterpart._deserialize_json(
                data["dataReplicationCounterpart"]
            )
        )
    if data.get("dataReplicationRole") is not None:
        out["data_replication_role"] = data["dataReplicationRole"]
    return out
