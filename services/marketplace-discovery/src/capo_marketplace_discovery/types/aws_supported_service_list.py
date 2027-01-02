"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#AwsSupportedServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.aws_supported_service

AwsSupportedServiceList: TypeAlias = list[
    "capo_marketplace_discovery.types.aws_supported_service.AwsSupportedService"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AwsSupportedServiceList:
    import capo_marketplace_discovery.types.aws_supported_service

    out: AwsSupportedServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.aws_supported_service._deserialize_json(
                item
            )
        )
    return out
