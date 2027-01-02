"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CampaignAssetActivationOutcomes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_asset_activation_outcome

CampaignAssetActivationOutcomes: TypeAlias = list[
    "capo_partnercentral_marketing.types.campaign_asset_activation_outcome.CampaignAssetActivationOutcome"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CampaignAssetActivationOutcomes:
    import capo_partnercentral_marketing.types.campaign_asset_activation_outcome

    out: CampaignAssetActivationOutcomes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.campaign_asset_activation_outcome._deserialize_cbor(
                item
            )
        )
    return out
