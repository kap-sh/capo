"""Generated from Smithy shape ``com.amazonaws.eventbridge#ReplicationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.replication_state


class ReplicationConfig(TypedDict, closed=True):
    state: NotRequired["capo_eventbridge.types.replication_state.ReplicationState"]
    """<p>The state of event replication.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReplicationConfig) -> dict:
    out: dict = {}
    if "state" in value:
        import capo_eventbridge.types.replication_state

        out["State"] = capo_eventbridge.types.replication_state._serialize_aws_json_1_1(
            value["state"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ReplicationConfig:
    out: ReplicationConfig = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_eventbridge.types.replication_state

        out["state"] = (
            capo_eventbridge.types.replication_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out
