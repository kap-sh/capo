"""Generated from Smithy shape ``com.amazonaws.autoscaling#DetachTrafficSourcesResultType``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class DetachTrafficSourcesResultType(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DetachTrafficSourcesResultType:
    out: DetachTrafficSourcesResultType = {}  # type: ignore[typeddict-item]
    return out
