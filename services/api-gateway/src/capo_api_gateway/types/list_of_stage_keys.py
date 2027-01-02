"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfStageKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.stage_key

ListOfStageKeys: TypeAlias = list["capo_api_gateway.types.stage_key.StageKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfStageKeys) -> list:
    import capo_api_gateway.types.stage_key

    out: list = []
    for item in value:
        out.append(capo_api_gateway.types.stage_key._serialize_json(item))
    return out
