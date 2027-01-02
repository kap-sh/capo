"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#__listOfVpcLink``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.vpc_link

__listOfVpcLink: TypeAlias = list["capo_apigatewayv2.types.vpc_link.VpcLink"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVpcLink:
    import capo_apigatewayv2.types.vpc_link

    out: __listOfVpcLink = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apigatewayv2.types.vpc_link._deserialize_json(item))
    return out
