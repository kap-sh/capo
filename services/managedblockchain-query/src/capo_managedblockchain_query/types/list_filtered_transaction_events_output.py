"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#ListFilteredTransactionEventsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.next_token
    import capo_managedblockchain_query.types.transaction_event_list


class ListFilteredTransactionEventsOutput(TypedDict, closed=True):
    events: (
        "capo_managedblockchain_query.types.transaction_event_list.TransactionEventList"
    )
    """<p>The transaction events returned by the request.</p>"""
    next_token: NotRequired["capo_managedblockchain_query.types.next_token.NextToken"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFilteredTransactionEventsOutput:
    out: ListFilteredTransactionEventsOutput = {}  # type: ignore[typeddict-item]
    if data.get("events") is not None:
        import capo_managedblockchain_query.types.transaction_event_list

        out["events"] = (
            capo_managedblockchain_query.types.transaction_event_list._deserialize_json(
                data["events"]
            )
        )
    else:
        out["events"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
