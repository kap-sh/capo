"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfPatchOperation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.patch_operation

ListOfPatchOperation: TypeAlias = list[
    "capo_api_gateway.types.patch_operation.PatchOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfPatchOperation) -> list:
    import capo_api_gateway.types.patch_operation

    out: list = []
    for item in value:
        out.append(capo_api_gateway.types.patch_operation._serialize_json(item))
    return out
