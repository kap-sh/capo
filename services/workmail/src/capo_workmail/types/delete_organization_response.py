"""Generated from Smithy shape ``com.amazonaws.workmail#DeleteOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.organization_id
    import capo_workmail.types.string


class DeleteOrganizationResponse(TypedDict, closed=True):
    organization_id: NotRequired["capo_workmail.types.organization_id.OrganizationId"]
    """<p>The organization ID.</p>"""
    state: NotRequired["capo_workmail.types.string.String"]
    """<p>The state of the organization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteOrganizationResponse:
    out: DeleteOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationId") is not None:
        out["organization_id"] = data["OrganizationId"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    return out
