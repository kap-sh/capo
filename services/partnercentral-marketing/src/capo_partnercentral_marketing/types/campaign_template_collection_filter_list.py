"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CampaignTemplateCollectionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_template_collection

CampaignTemplateCollectionFilterList: TypeAlias = list[
    "capo_partnercentral_marketing.types.campaign_template_collection.CampaignTemplateCollection"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CampaignTemplateCollectionFilterList) -> list:
    import capo_partnercentral_marketing.types.campaign_template_collection

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_marketing.types.campaign_template_collection._serialize_cbor(
                item
            )
        )
    return out
