"""Generated from Smithy shape ``com.amazonaws.appmonetization#EvaluatedPlanPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.evaluated_plan_price

EvaluatedPlanPriceList: TypeAlias = list[
    "capo_appmonetization.types.evaluated_plan_price.EvaluatedPlanPrice"
]


# --- restJson1 ser/de ---
def serialize_json(value: EvaluatedPlanPriceList) -> list:
    import capo_appmonetization.types.evaluated_plan_price

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.evaluated_plan_price.serialize_json(item))
    return out


def deserialize_json(data: list) -> EvaluatedPlanPriceList:
    import capo_appmonetization.types.evaluated_plan_price

    out: EvaluatedPlanPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.evaluated_plan_price.deserialize_json(item)
        )
    return out
