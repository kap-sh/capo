"""Generated from Smithy shape ``com.amazonaws.securityhub#DeclineInvitationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_id_list


class DeclineInvitationsRequest(TypedDict, closed=True):
    account_ids: NotRequired["capo_securityhub.types.account_id_list.AccountIdList"]
    """<p>The list of prospective member account IDs for which to decline an invitation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeclineInvitationsRequest) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_securityhub.types.account_id_list

        out["AccountIds"] = capo_securityhub.types.account_id_list._serialize_json(
            value["account_ids"]
        )
    return out
