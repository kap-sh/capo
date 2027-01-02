"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#GetCampaignAssetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_asset_id
    import capo_partnercentral_marketing.types.campaign_identifier
    import capo_partnercentral_marketing.types.catalog


class GetCampaignAssetRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_marketing.types.catalog.Catalog"
    """The catalog (AWS or Sandbox)."""
    campaign_identifier: (
        "capo_partnercentral_marketing.types.campaign_identifier.CampaignIdentifier"
    )
    """The campaign identifier."""
    campaign_asset_identifier: (
        "capo_partnercentral_marketing.types.campaign_asset_id.CampaignAssetId"
    )
    """The asset identifier."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetCampaignAssetRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_marketing.types.catalog

    out["Catalog"] = capo_partnercentral_marketing.types.catalog._serialize_cbor(
        value["catalog"]
    )
    out["CampaignIdentifier"] = value["campaign_identifier"]
    out["CampaignAssetIdentifier"] = value["campaign_asset_identifier"]
    return out
