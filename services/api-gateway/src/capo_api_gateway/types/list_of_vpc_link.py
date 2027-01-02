"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfVpcLink``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.vpc_link

ListOfVpcLink: TypeAlias = list["capo_api_gateway.types.vpc_link.VpcLink"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfVpcLink:
    import capo_api_gateway.types.vpc_link

    out: ListOfVpcLink = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.vpc_link._deserialize_json(item))
    return out
