"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#BatchCreateCampaignAssetResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.batch_create_campaign_asset_result

BatchCreateCampaignAssetResults: TypeAlias = list[
    "capo_partnercentral_marketing.types.batch_create_campaign_asset_result.BatchCreateCampaignAssetResult"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchCreateCampaignAssetResults:
    import capo_partnercentral_marketing.types.batch_create_campaign_asset_result

    out: BatchCreateCampaignAssetResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.batch_create_campaign_asset_result._deserialize_cbor(
                item
            )
        )
    return out
