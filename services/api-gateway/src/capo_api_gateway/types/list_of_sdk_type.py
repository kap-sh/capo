"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfSdkType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.sdk_type

ListOfSdkType: TypeAlias = list["capo_api_gateway.types.sdk_type.SdkType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfSdkType:
    import capo_api_gateway.types.sdk_type

    out: ListOfSdkType = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.sdk_type._deserialize_json(item))
    return out
