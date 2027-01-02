"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfSdkConfigurationProperty``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.sdk_configuration_property

ListOfSdkConfigurationProperty: TypeAlias = list[
    "capo_api_gateway.types.sdk_configuration_property.SdkConfigurationProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfSdkConfigurationProperty:
    import capo_api_gateway.types.sdk_configuration_property

    out: ListOfSdkConfigurationProperty = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_api_gateway.types.sdk_configuration_property._deserialize_json(item)
        )
    return out
