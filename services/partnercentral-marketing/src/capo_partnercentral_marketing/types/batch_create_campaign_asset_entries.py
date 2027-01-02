"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#BatchCreateCampaignAssetEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.batch_create_campaign_asset_entry

BatchCreateCampaignAssetEntries: TypeAlias = list[
    "capo_partnercentral_marketing.types.batch_create_campaign_asset_entry.BatchCreateCampaignAssetEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchCreateCampaignAssetEntries) -> list:
    import capo_partnercentral_marketing.types.batch_create_campaign_asset_entry

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_marketing.types.batch_create_campaign_asset_entry._serialize_cbor(
                item
            )
        )
    return out
