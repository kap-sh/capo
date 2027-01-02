"""Generated from Smithy shape ``com.amazonaws.iam#UpdateRoleResponse``."""

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element


class UpdateRoleResponse(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateRoleResponse:
    out: UpdateRoleResponse = {}  # type: ignore[typeddict-item]
    return out
