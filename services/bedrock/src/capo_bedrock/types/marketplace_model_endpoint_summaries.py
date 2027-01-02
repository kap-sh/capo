"""Generated from Smithy shape ``com.amazonaws.bedrock#MarketplaceModelEndpointSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.marketplace_model_endpoint_summary

MarketplaceModelEndpointSummaries: TypeAlias = list[
    "capo_bedrock.types.marketplace_model_endpoint_summary.MarketplaceModelEndpointSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MarketplaceModelEndpointSummaries:
    import capo_bedrock.types.marketplace_model_endpoint_summary

    out: MarketplaceModelEndpointSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.marketplace_model_endpoint_summary._deserialize_json(
                item
            )
        )
    return out
