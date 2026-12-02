"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedCreditPack``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.action_name
    import capo_appmonetization.types.price
    import capo_appmonetization.types.quota_amount
    import capo_appmonetization.types.recommended_plan_name


class RecommendedCreditPack(TypedDict, closed=True):
    name: "capo_appmonetization.types.recommended_plan_name.RecommendedPlanName"
    """Pack name shown to buyers."""
    action_name: "capo_appmonetization.types.action_name.ActionName"
    quantity: "capo_appmonetization.types.quota_amount.QuotaAmount"
    """Units in the pack."""
    price: "capo_appmonetization.types.price.Price"
    """The pack price."""


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedCreditPack) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["actionName"] = value["action_name"]
    out["quantity"] = value["quantity"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    return out


def deserialize_json(data: dict) -> RecommendedCreditPack:
    out: RecommendedCreditPack = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    else:
        out["action_name"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = 0
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("RecommendedCreditPack.price required")
    return out
