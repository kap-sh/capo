"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateOneTimePriceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.one_time_price


class UpdateOneTimePriceResponse(TypedDict, closed=True):
    one_time_price: "capo_appmonetization.types.one_time_price.OneTimePrice"
    """The updated one-time price."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateOneTimePriceResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.one_time_price

    out["oneTimePrice"] = capo_appmonetization.types.one_time_price.serialize_json(
        value["one_time_price"]
    )
    return out


def deserialize_json(data: dict) -> UpdateOneTimePriceResponse:
    out: UpdateOneTimePriceResponse = {}  # type: ignore[typeddict-item]
    if data.get("oneTimePrice") is not None:
        import capo_appmonetization.types.one_time_price

        out["one_time_price"] = (
            capo_appmonetization.types.one_time_price.deserialize_json(
                data["oneTimePrice"]
            )
        )
    else:
        raise DeserializationError("UpdateOneTimePriceResponse.one_time_price required")
    return out
