"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CampaignStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_state

CampaignStateList: TypeAlias = list[
    "capo_partnercentral_marketing.types.campaign_state.CampaignState"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CampaignStateList) -> list:
    import capo_partnercentral_marketing.types.campaign_state

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_marketing.types.campaign_state._serialize_cbor(item)
        )
    return out
