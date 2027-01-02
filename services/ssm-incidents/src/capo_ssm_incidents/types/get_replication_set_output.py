"""Generated from Smithy shape ``com.amazonaws.ssmincidents#GetReplicationSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ssm_incidents.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ssm_incidents.types.replication_set


class GetReplicationSetOutput(TypedDict, closed=True):
    replication_set: "capo_ssm_incidents.types.replication_set.ReplicationSet"
    """<p>Details of the replication set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetReplicationSetOutput:
    out: GetReplicationSetOutput = {}  # type: ignore[typeddict-item]
    if data.get("replicationSet") is not None:
        import capo_ssm_incidents.types.replication_set

        out["replication_set"] = (
            capo_ssm_incidents.types.replication_set._deserialize_json(
                data["replicationSet"]
            )
        )
    else:
        raise DeserializationError("GetReplicationSetOutput.replication_set required")
    return out
