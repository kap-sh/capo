"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfARNs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.provider_arn

ListOfARNs: TypeAlias = list["capo_api_gateway.types.provider_arn.ProviderARN"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfARNs) -> list:
    return list(value)


def _deserialize_json(data: list) -> ListOfARNs:
    return [item for item in data if item is not None]
