"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListOfferingTransactionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.offering_transactions
    import capo_device_farm.types.pagination_token


class ListOfferingTransactionsResult(TypedDict, closed=True):
    offering_transactions: NotRequired[
        "capo_device_farm.types.offering_transactions.OfferingTransactions"
    ]
    """<p>The audit log of subscriptions you have purchased and modified through AWS Device Farm.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListOfferingTransactionsResult:
    out: ListOfferingTransactionsResult = {}  # type: ignore[typeddict-item]
    if data.get("offeringTransactions") is not None:
        import capo_device_farm.types.offering_transactions

        out["offering_transactions"] = (
            capo_device_farm.types.offering_transactions._deserialize_aws_json_1_1(
                data["offeringTransactions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
