"""Generated from Smithy shape ``com.amazonaws.mturk#ListBonusPaymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.bonus_payment_list
    import capo_mturk.types.integer
    import capo_mturk.types.pagination_token


class ListBonusPaymentsResponse(TypedDict, closed=True):
    num_results: NotRequired["capo_mturk.types.integer.Integer"]
    """<p>The number of bonus payments on this page in the filtered results list, equivalent to the number of bonus payments being returned by this call. </p>"""
    next_token: NotRequired["capo_mturk.types.pagination_token.PaginationToken"]
    bonus_payments: NotRequired["capo_mturk.types.bonus_payment_list.BonusPaymentList"]
    """<p>A successful request to the ListBonusPayments operation returns a list of BonusPayment objects. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBonusPaymentsResponse:
    out: ListBonusPaymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NumResults") is not None:
        out["num_results"] = data["NumResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BonusPayments") is not None:
        import capo_mturk.types.bonus_payment_list

        out["bonus_payments"] = (
            capo_mturk.types.bonus_payment_list._deserialize_aws_json_1_1(
                data["BonusPayments"]
            )
        )
    return out
