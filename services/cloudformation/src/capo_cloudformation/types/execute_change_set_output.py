"""Generated from Smithy shape ``com.amazonaws.cloudformation#ExecuteChangeSetOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class ExecuteChangeSetOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ExecuteChangeSetOutput:
    out: ExecuteChangeSetOutput = {}  # type: ignore[typeddict-item]
    return out
