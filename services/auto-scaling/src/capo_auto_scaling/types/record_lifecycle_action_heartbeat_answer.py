"""Generated from Smithy shape ``com.amazonaws.autoscaling#RecordLifecycleActionHeartbeatAnswer``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class RecordLifecycleActionHeartbeatAnswer(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecordLifecycleActionHeartbeatAnswer:
    out: RecordLifecycleActionHeartbeatAnswer = {}  # type: ignore[typeddict-item]
    return out
