"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeregisterTypeOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class DeregisterTypeOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeregisterTypeOutput:
    out: DeregisterTypeOutput = {}  # type: ignore[typeddict-item]
    return out
