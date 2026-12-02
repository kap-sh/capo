"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.action_name
    import capo_appmonetization.types.price
    import capo_appmonetization.types.recommended_plan_code


class PlanPrice(TypedDict, closed=True):
    plan_code: "capo_appmonetization.types.recommended_plan_code.RecommendedPlanCode"
    """Plan code as returned in `plans`, for example `pro`. Each plan code appears once."""
    action_name: NotRequired["capo_appmonetization.types.action_name.ActionName"]
    """With `pay_as_you_go` only: the action this rate is for, one of `actions[].name`; the other actions keep their recommended rates. Absent on `pay_as_you_go`: one rate for every charged action, accepted only when `pricingModel` is PER_USE."""
    price: "capo_appmonetization.types.price.Price"
    """Price per billing cycle, or per use for `pay_as_you_go` (at least 0.01). A whole number of cents. USD only: another currencyCode is rejected."""


# --- restJson1 ser/de ---
def serialize_json(value: PlanPrice) -> dict:
    out: dict = {}
    out["planCode"] = value["plan_code"]
    if "action_name" in value:
        out["actionName"] = value["action_name"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    return out


def deserialize_json(data: dict) -> PlanPrice:
    out: PlanPrice = {}  # type: ignore[typeddict-item]
    if data.get("planCode") is not None:
        out["plan_code"] = data["planCode"]
    else:
        out["plan_code"] = ""
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("PlanPrice.price required")
    return out
