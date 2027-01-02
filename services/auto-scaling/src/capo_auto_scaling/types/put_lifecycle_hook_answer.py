"""Generated from Smithy shape ``com.amazonaws.autoscaling#PutLifecycleHookAnswer``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class PutLifecycleHookAnswer(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PutLifecycleHookAnswer:
    out: PutLifecycleHookAnswer = {}  # type: ignore[typeddict-item]
    return out
