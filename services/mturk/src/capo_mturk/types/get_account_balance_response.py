"""Generated from Smithy shape ``com.amazonaws.mturk#GetAccountBalanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.currency_amount


class GetAccountBalanceResponse(TypedDict, closed=True):
    available_balance: NotRequired["capo_mturk.types.currency_amount.CurrencyAmount"]
    on_hold_balance: NotRequired["capo_mturk.types.currency_amount.CurrencyAmount"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAccountBalanceResponse:
    out: GetAccountBalanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("AvailableBalance") is not None:
        out["available_balance"] = data["AvailableBalance"]
    if data.get("OnHoldBalance") is not None:
        out["on_hold_balance"] = data["OnHoldBalance"]
    return out
