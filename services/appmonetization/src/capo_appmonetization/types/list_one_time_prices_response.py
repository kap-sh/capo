"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListOneTimePricesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.one_time_price_list


class ListOneTimePricesResponse(TypedDict, closed=True):
    one_time_prices: "capo_appmonetization.types.one_time_price_list.OneTimePriceList"
    """The one-time prices for the app."""
    next_token: NotRequired["str"]
    """The pagination token to use in a subsequent call to retrieve the next page of results. This value is absent when there are no more results to return."""


# --- restJson1 ser/de ---
def serialize_json(value: ListOneTimePricesResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.one_time_price_list

    out["oneTimePrices"] = (
        capo_appmonetization.types.one_time_price_list.serialize_json(
            value["one_time_prices"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListOneTimePricesResponse:
    out: ListOneTimePricesResponse = {}  # type: ignore[typeddict-item]
    if data.get("oneTimePrices") is not None:
        import capo_appmonetization.types.one_time_price_list

        out["one_time_prices"] = (
            capo_appmonetization.types.one_time_price_list.deserialize_json(
                data["oneTimePrices"]
            )
        )
    else:
        out["one_time_prices"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
