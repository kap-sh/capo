"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfDeployment``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.deployment

ListOfDeployment: TypeAlias = list["capo_api_gateway.types.deployment.Deployment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDeployment:
    import capo_api_gateway.types.deployment

    out: ListOfDeployment = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.deployment._deserialize_json(item))
    return out
