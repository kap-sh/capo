"""Generated from Smithy shape ``com.amazonaws.auditmanager#RegisterOrganizationAdminAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.account_id
    import capo_auditmanager.types.organization_id


class RegisterOrganizationAdminAccountResponse(TypedDict, closed=True):
    admin_account_id: NotRequired["capo_auditmanager.types.account_id.AccountId"]
    """<p> The identifier for the delegated administrator account. </p>"""
    organization_id: NotRequired[
        "capo_auditmanager.types.organization_id.organizationId"
    ]
    """<p> The identifier for the organization. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterOrganizationAdminAccountResponse:
    out: RegisterOrganizationAdminAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("adminAccountId") is not None:
        out["admin_account_id"] = data["adminAccountId"]
    if data.get("organizationId") is not None:
        out["organization_id"] = data["organizationId"]
    return out
