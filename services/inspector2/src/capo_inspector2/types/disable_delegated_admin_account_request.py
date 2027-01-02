"""Generated from Smithy shape ``com.amazonaws.inspector2#DisableDelegatedAdminAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id


class DisableDelegatedAdminAccountRequest(TypedDict, closed=True):
    delegated_admin_account_id: "capo_inspector2.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the current Amazon Inspector delegated administrator.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisableDelegatedAdminAccountRequest) -> dict:
    out: dict = {}
    out["delegatedAdminAccountId"] = value["delegated_admin_account_id"]
    return out
