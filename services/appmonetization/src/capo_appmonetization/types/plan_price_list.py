"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanPriceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.plan_price

PlanPriceList: TypeAlias = list["capo_appmonetization.types.plan_price.PlanPrice"]


# --- restJson1 ser/de ---
def serialize_json(value: PlanPriceList) -> list:
    import capo_appmonetization.types.plan_price

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.plan_price.serialize_json(item))
    return out


def deserialize_json(data: list) -> PlanPriceList:
    import capo_appmonetization.types.plan_price

    out: PlanPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.plan_price.deserialize_json(item))
    return out


def redact_sensitive(value: PlanPriceList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
