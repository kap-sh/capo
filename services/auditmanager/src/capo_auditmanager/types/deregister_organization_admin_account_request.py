"""Generated from Smithy shape ``com.amazonaws.auditmanager#DeregisterOrganizationAdminAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.account_id


class DeregisterOrganizationAdminAccountRequest(TypedDict, closed=True):
    admin_account_id: NotRequired["capo_auditmanager.types.account_id.AccountId"]
    """<p> The identifier for the administrator account. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeregisterOrganizationAdminAccountRequest) -> dict:
    out: dict = {}
    if "admin_account_id" in value:
        out["adminAccountId"] = value["admin_account_id"]
    return out
