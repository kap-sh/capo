"""Generated from Smithy shape ``com.amazonaws.guardduty#AdminAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.admin_status
    import capo_guardduty.types.string


class AdminAccount(TypedDict, closed=True):
    admin_account_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Web Services account ID for the account.</p>"""
    admin_status: NotRequired["capo_guardduty.types.admin_status.AdminStatus"]
    """<p>Indicates whether the account is enabled as the delegated administrator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdminAccount:
    out: AdminAccount = {}  # type: ignore[typeddict-item]
    if data.get("adminAccountId") is not None:
        out["admin_account_id"] = data["adminAccountId"]
    if data.get("adminStatus") is not None:
        import capo_guardduty.types.admin_status

        out["admin_status"] = capo_guardduty.types.admin_status._deserialize_json(
            data["adminStatus"]
        )
    return out
