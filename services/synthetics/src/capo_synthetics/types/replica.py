"""Generated from Smithy shape ``com.amazonaws.synthetics#Replica``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.canary_state
    import capo_synthetics.types.location
    import capo_synthetics.types.replication_status
    import capo_synthetics.types.timestamp
    import capo_synthetics.types.vpc_config_output


class Replica(TypedDict, closed=True):
    location: NotRequired["capo_synthetics.types.location.Location"]
    """<p>The Amazon Web Services Region where this replica is located.</p>"""
    replication_status: NotRequired[
        "capo_synthetics.types.replication_status.ReplicationStatus"
    ]
    """<p>A structure that contains information about the replication status of this replica.</p>"""
    canary_state: NotRequired["capo_synthetics.types.canary_state.CanaryState"]
    """<p>The current state of the canary in this replica location.</p>"""
    last_modified: NotRequired["capo_synthetics.types.timestamp.Timestamp"]
    """<p>The date and time that the replica was last modified.</p>"""
    vpc_config: NotRequired["capo_synthetics.types.vpc_config_output.VpcConfigOutput"]
    """<p>The VPC configuration for the canary replica in this location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Replica:
    out: Replica = {}  # type: ignore[typeddict-item]
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    if data.get("ReplicationStatus") is not None:
        import capo_synthetics.types.replication_status

        out["replication_status"] = (
            capo_synthetics.types.replication_status._deserialize_json(
                data["ReplicationStatus"]
            )
        )
    if data.get("CanaryState") is not None:
        import capo_synthetics.types.canary_state

        out["canary_state"] = capo_synthetics.types.canary_state._deserialize_json(
            data["CanaryState"]
        )
    if data.get("LastModified") is not None:
        import capo_synthetics.types.timestamp

        out["last_modified"] = capo_synthetics.types.timestamp._deserialize_json(
            data["LastModified"]
        )
    if data.get("VpcConfig") is not None:
        import capo_synthetics.types.vpc_config_output

        out["vpc_config"] = capo_synthetics.types.vpc_config_output._deserialize_json(
            data["VpcConfig"]
        )
    return out
