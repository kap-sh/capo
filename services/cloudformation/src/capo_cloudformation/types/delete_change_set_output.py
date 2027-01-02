"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeleteChangeSetOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class DeleteChangeSetOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteChangeSetOutput:
    out: DeleteChangeSetOutput = {}  # type: ignore[typeddict-item]
    return out
