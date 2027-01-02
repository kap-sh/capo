"""Generated from Smithy shape ``com.amazonaws.cloudtrail#DeregisterOrganizationDelegatedAdminRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.account_id


class DeregisterOrganizationDelegatedAdminRequest(TypedDict, closed=True):
    delegated_admin_account_id: "capo_cloudtrail.types.account_id.AccountId"
    """<p>A delegated administrator account ID. This is a member account in an organization that is currently designated as a delegated administrator.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeregisterOrganizationDelegatedAdminRequest) -> dict:
    out: dict = {}
    out["DelegatedAdminAccountId"] = value["delegated_admin_account_id"]
    return out
