"""Generated from Smithy shape ``com.amazonaws.workmail#ListAccessControlRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.organization_id


class ListAccessControlRulesRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The identifier for the organization.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAccessControlRulesRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    return out
