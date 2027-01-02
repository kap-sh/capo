"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#ListTransactionsSort``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.list_transactions_sort_by
    import capo_managedblockchain_query.types.sort_order


class ListTransactionsSort(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_managedblockchain_query.types.list_transactions_sort_by.ListTransactionsSortBy"
    ]
    """<p>Defaults to the value <code>TRANSACTION_TIMESTAMP</code>.</p>"""
    sort_order: NotRequired["capo_managedblockchain_query.types.sort_order.SortOrder"]
    """<p>The container for the <i>sort order</i> for <code>ListTransactions</code>. The <code>SortOrder</code> field only accepts the values <code>ASCENDING</code> and <code>DESCENDING</code>. Not providing <code>SortOrder</code> will default to <code>ASCENDING</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTransactionsSort) -> dict:
    out: dict = {}
    if "sort_by" in value:
        out["sortBy"] = value["sort_by"]
    if "sort_order" in value:
        out["sortOrder"] = value["sort_order"]
    return out
