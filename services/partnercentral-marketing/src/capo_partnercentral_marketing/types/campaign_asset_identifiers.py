"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CampaignAssetIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_asset_id

CampaignAssetIdentifiers: TypeAlias = list[
    "capo_partnercentral_marketing.types.campaign_asset_id.CampaignAssetId"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CampaignAssetIdentifiers) -> list:
    return list(value)
