"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfDocumentationVersion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.documentation_version

ListOfDocumentationVersion: TypeAlias = list[
    "capo_api_gateway.types.documentation_version.DocumentationVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDocumentationVersion:
    import capo_api_gateway.types.documentation_version

    out: ListOfDocumentationVersion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.documentation_version._deserialize_json(item))
    return out
