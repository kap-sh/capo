"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfDocumentationPart``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.documentation_part

ListOfDocumentationPart: TypeAlias = list[
    "capo_api_gateway.types.documentation_part.DocumentationPart"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDocumentationPart:
    import capo_api_gateway.types.documentation_part

    out: ListOfDocumentationPart = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.documentation_part._deserialize_json(item))
    return out
