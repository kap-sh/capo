"""Generated from Smithy shape ``com.amazonaws.securityhub#DeclineInvitationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.result_list


class DeclineInvitationsResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired["capo_securityhub.types.result_list.ResultList"]
    """<p>The list of Amazon Web Services accounts that were not processed. For each account, the list includes the account ID and the email address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeclineInvitationsResponse:
    out: DeclineInvitationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UnprocessedAccounts") is not None:
        import capo_securityhub.types.result_list

        out["unprocessed_accounts"] = (
            capo_securityhub.types.result_list._deserialize_json(
                data["UnprocessedAccounts"]
            )
        )
    return out
