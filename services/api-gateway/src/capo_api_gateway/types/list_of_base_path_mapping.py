"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfBasePathMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.base_path_mapping

ListOfBasePathMapping: TypeAlias = list[
    "capo_api_gateway.types.base_path_mapping.BasePathMapping"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ListOfBasePathMapping:
    import capo_api_gateway.types.base_path_mapping

    out: ListOfBasePathMapping = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.base_path_mapping.deserialize_json(item))
    return out
