"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetOneTimePriceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.one_time_price


class GetOneTimePriceResponse(TypedDict, closed=True):
    one_time_price: "capo_appmonetization.types.one_time_price.OneTimePrice"
    """The requested one-time price."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOneTimePriceResponse:
    out: GetOneTimePriceResponse = {}  # type: ignore[typeddict-item]
    if data.get("oneTimePrice") is not None:
        import capo_appmonetization.types.one_time_price

        out["one_time_price"] = (
            capo_appmonetization.types.one_time_price._deserialize_json(
                data["oneTimePrice"]
            )
        )
    else:
        raise DeserializationError("GetOneTimePriceResponse.one_time_price required")
    return out
