"""Generated from Smithy shape ``com.amazonaws.cloudformation#ActivateOrganizationsAccessOutput``."""

from typing_extensions import TypedDict

from capo_cloudformation._protocol.xml import Element


class ActivateOrganizationsAccessOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ActivateOrganizationsAccessOutput:
    out: ActivateOrganizationsAccessOutput = {}  # type: ignore[typeddict-item]
    return out
