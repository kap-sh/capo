"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiAccessConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_access_configuration

ApiAccessConfigurationList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_access_configuration.ApiAccessConfiguration"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiAccessConfigurationList) -> list:
    import capo_marketplace_discovery.types.api_access_configuration

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.api_access_configuration.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> ApiAccessConfigurationList:
    import capo_marketplace_discovery.types.api_access_configuration

    out: ApiAccessConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_access_configuration.deserialize_json(
                item
            )
        )
    return out
