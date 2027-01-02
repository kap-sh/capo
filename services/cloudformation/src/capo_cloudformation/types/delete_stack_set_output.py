"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeleteStackSetOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class DeleteStackSetOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteStackSetOutput:
    out: DeleteStackSetOutput = {}  # type: ignore[typeddict-item]
    return out
