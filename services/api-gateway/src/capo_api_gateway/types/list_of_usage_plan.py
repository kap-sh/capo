"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfUsagePlan``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.usage_plan

ListOfUsagePlan: TypeAlias = list["capo_api_gateway.types.usage_plan.UsagePlan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfUsagePlan:
    import capo_api_gateway.types.usage_plan

    out: ListOfUsagePlan = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.usage_plan._deserialize_json(item))
    return out
