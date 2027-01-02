"""Generated from Smithy shape ``com.amazonaws.detective#DeleteMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.account_id_list
    import capo_detective.types.unprocessed_account_list


class DeleteMembersResponse(TypedDict, closed=True):
    account_ids: NotRequired["capo_detective.types.account_id_list.AccountIdList"]
    """<p>The list of Amazon Web Services account identifiers for the member accounts that Detective successfully removed from the behavior graph.</p>"""
    unprocessed_accounts: NotRequired[
        "capo_detective.types.unprocessed_account_list.UnprocessedAccountList"
    ]
    """<p>The list of member accounts that Detective was not able to remove from the behavior graph. For each member account, provides the reason that the deletion could not be processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteMembersResponse:
    out: DeleteMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountIds") is not None:
        import capo_detective.types.account_id_list

        out["account_ids"] = capo_detective.types.account_id_list._deserialize_json(
            data["AccountIds"]
        )
    if data.get("UnprocessedAccounts") is not None:
        import capo_detective.types.unprocessed_account_list

        out["unprocessed_accounts"] = (
            capo_detective.types.unprocessed_account_list._deserialize_json(
                data["UnprocessedAccounts"]
            )
        )
    return out
