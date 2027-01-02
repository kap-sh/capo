"""Generated from Smithy shape ``com.amazonaws.guardduty#EnableOrganizationAdminAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class EnableOrganizationAdminAccountRequest(TypedDict, closed=True):
    admin_account_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Web Services account ID for the organization account to be enabled as a GuardDuty delegated administrator.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnableOrganizationAdminAccountRequest) -> dict:
    out: dict = {}
    if "admin_account_id" in value:
        out["adminAccountId"] = value["admin_account_id"]
    return out
