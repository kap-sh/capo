"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#GetCampaignTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign_template_id
    import capo_partnercentral_marketing.types.catalog


class GetCampaignTemplateRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_marketing.types.catalog.Catalog"
    """The catalog (AWS or Sandbox)."""
    identifier: (
        "capo_partnercentral_marketing.types.campaign_template_id.CampaignTemplateId"
    )
    """The campaign template's id. A campaign template has no ARN (DG-084)."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetCampaignTemplateRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_marketing.types.catalog

    out["Catalog"] = capo_partnercentral_marketing.types.catalog._serialize_cbor(
        value["catalog"]
    )
    out["Identifier"] = value["identifier"]
    return out
