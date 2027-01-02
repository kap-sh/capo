"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiAuthorizationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_authorization_type

ApiAuthorizationTypeList: TypeAlias = list[
    "capo_marketplace_discovery.types.api_authorization_type.ApiAuthorizationType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApiAuthorizationTypeList:
    import capo_marketplace_discovery.types.api_authorization_type

    out: ApiAuthorizationTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.api_authorization_type._deserialize_json(
                item
            )
        )
    return out
