"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListLinkedWhatsAppBusinessAccountsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_summary_list
    import capo_socialmessaging.types.next_token


class ListLinkedWhatsAppBusinessAccountsOutput(TypedDict, closed=True):
    linked_accounts: NotRequired[
        "capo_socialmessaging.types.linked_whats_app_business_account_summary_list.LinkedWhatsAppBusinessAccountSummaryList"
    ]
    """<p>A list of WhatsApp Business Accounts linked to your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_socialmessaging.types.next_token.NextToken"]
    """<p>The next token for pagination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLinkedWhatsAppBusinessAccountsOutput:
    out: ListLinkedWhatsAppBusinessAccountsOutput = {}  # type: ignore[typeddict-item]
    if data.get("linkedAccounts") is not None:
        import capo_socialmessaging.types.linked_whats_app_business_account_summary_list

        out["linked_accounts"] = (
            capo_socialmessaging.types.linked_whats_app_business_account_summary_list._deserialize_json(
                data["linkedAccounts"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
