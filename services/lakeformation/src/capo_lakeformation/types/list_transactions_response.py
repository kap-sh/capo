"""Generated from Smithy shape ``com.amazonaws.lakeformation#ListTransactionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.token_string
    import capo_lakeformation.types.transaction_description_list


class ListTransactionsResponse(TypedDict, closed=True):
    transactions: NotRequired[
        "capo_lakeformation.types.transaction_description_list.TransactionDescriptionList"
    ]
    """<p>A list of transactions. The record for each transaction is a <code>TransactionDescription</code> object.</p>"""
    next_token: NotRequired["capo_lakeformation.types.token_string.TokenString"]
    """<p>A continuation token indicating whether additional data is available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTransactionsResponse:
    out: ListTransactionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Transactions") is not None:
        import capo_lakeformation.types.transaction_description_list

        out["transactions"] = (
            capo_lakeformation.types.transaction_description_list._deserialize_json(
                data["Transactions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
