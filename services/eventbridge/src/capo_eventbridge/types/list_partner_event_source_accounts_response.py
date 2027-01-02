"""Generated from Smithy shape ``com.amazonaws.eventbridge#ListPartnerEventSourceAccountsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.next_token
    import capo_eventbridge.types.partner_event_source_account_list


class ListPartnerEventSourceAccountsResponse(TypedDict, closed=True):
    partner_event_source_accounts: NotRequired[
        "capo_eventbridge.types.partner_event_source_account_list.PartnerEventSourceAccountList"
    ]
    """<p>The list of partner event sources returned by the operation.</p>"""
    next_token: NotRequired["capo_eventbridge.types.next_token.NextToken"]
    """<p>A token indicating there are more results available. If there are no more results, no token is included in the response.</p> <p>The value of <code>nextToken</code> is a unique pagination token for each page. To retrieve the next page of results, make the call again using the returned token. Keep all other arguments unchanged.</p> <p> Using an expired pagination token results in an <code>HTTP 400 InvalidToken</code> error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPartnerEventSourceAccountsResponse:
    out: ListPartnerEventSourceAccountsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PartnerEventSourceAccounts") is not None:
        import capo_eventbridge.types.partner_event_source_account_list

        out["partner_event_source_accounts"] = (
            capo_eventbridge.types.partner_event_source_account_list._deserialize_aws_json_1_1(
                data["PartnerEventSourceAccounts"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
