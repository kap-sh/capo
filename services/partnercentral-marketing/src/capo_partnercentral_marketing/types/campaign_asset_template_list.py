"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CampaignAssetTemplateList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_asset_template

CampaignAssetTemplateList: TypeAlias = list[
    "capo_partnercentral_marketing.types.campaign_asset_template.CampaignAssetTemplate"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CampaignAssetTemplateList:
    import capo_partnercentral_marketing.types.campaign_asset_template

    out: CampaignAssetTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.campaign_asset_template._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: CampaignAssetTemplateList) -> list[Any]:
    import capo_partnercentral_marketing.types.campaign_asset_template

    return [
        capo_partnercentral_marketing.types.campaign_asset_template._redact_sensitive(
            item
        )
        for item in value
    ]
