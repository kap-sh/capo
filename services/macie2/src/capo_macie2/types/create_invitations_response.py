"""Generated from Smithy shape ``com.amazonaws.macie2#CreateInvitationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_unprocessed_account


class CreateInvitationsResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired[
        "capo_macie2.types.__list_of_unprocessed_account.__listOfUnprocessedAccount"
    ]
    """<p>An array of objects, one for each account whose invitation hasn't been processed. Each object identifies the account and explains why the invitation hasn't been processed for the account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateInvitationsResponse:
    out: CreateInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("unprocessedAccounts") is not None:
        import capo_macie2.types.__list_of_unprocessed_account

        out["unprocessed_accounts"] = (
            capo_macie2.types.__list_of_unprocessed_account._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
