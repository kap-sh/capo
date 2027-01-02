"""Generated from Smithy shape ``com.amazonaws.macie2#DeclineInvitationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_unprocessed_account


class DeclineInvitationsResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired[
        "capo_macie2.types.__list_of_unprocessed_account.__listOfUnprocessedAccount"
    ]
    """<p>An array of objects, one for each account whose invitation hasn't been declined. Each object identifies the account and explains why the request hasn't been processed for that account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeclineInvitationsResponse:
    out: DeclineInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("unprocessedAccounts") is not None:
        import capo_macie2.types.__list_of_unprocessed_account

        out["unprocessed_accounts"] = (
            capo_macie2.types.__list_of_unprocessed_account._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
