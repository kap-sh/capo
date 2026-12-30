"""Generated from Smithy shape ``com.amazonaws.autoscaling#PutWarmPoolAnswer``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class PutWarmPoolAnswer(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> PutWarmPoolAnswer:
    out: PutWarmPoolAnswer = {}  # type: ignore[typeddict-item]
    return out
