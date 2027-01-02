"""Generated from Smithy shape ``com.amazonaws.autoscaling#DeleteWarmPoolAnswer``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class DeleteWarmPoolAnswer(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteWarmPoolAnswer:
    out: DeleteWarmPoolAnswer = {}  # type: ignore[typeddict-item]
    return out
