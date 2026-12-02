"""Generated from Smithy shape ``com.amazonaws.appmonetization#UnitPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.action_name
    import capo_appmonetization.types.price


class UnitPrice(TypedDict, closed=True):
    action_name: "capo_appmonetization.types.action_name.ActionName"
    price: "capo_appmonetization.types.price.Price"
    """The price per use."""


# --- restJson1 ser/de ---
def serialize_json(value: UnitPrice) -> dict:
    out: dict = {}
    out["actionName"] = value["action_name"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    return out


def deserialize_json(data: dict) -> UnitPrice:
    out: UnitPrice = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    else:
        out["action_name"] = ""
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("UnitPrice.price required")
    return out
