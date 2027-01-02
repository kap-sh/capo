"""Generated from Smithy shape ``com.amazonaws.autoscaling#DeleteLifecycleHookAnswer``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class DeleteLifecycleHookAnswer(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteLifecycleHookAnswer:
    out: DeleteLifecycleHookAnswer = {}  # type: ignore[typeddict-item]
    return out
