"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#GetCampaignResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_partnercentral_marketing.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.campaign


class GetCampaignResponse(TypedDict, closed=True):
    campaign: "capo_partnercentral_marketing.types.campaign.Campaign"
    """The campaign."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetCampaignResponse:
    out: GetCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("Campaign") is not None:
        import capo_partnercentral_marketing.types.campaign

        out["campaign"] = (
            capo_partnercentral_marketing.types.campaign._deserialize_cbor(
                data["Campaign"]
            )
        )
    else:
        raise DeserializationError("GetCampaignResponse.campaign required")
    return out


def _redact_sensitive(value: GetCampaignResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "campaign" in value:
        import capo_partnercentral_marketing.types.campaign

        out["campaign"] = (
            capo_partnercentral_marketing.types.campaign._redact_sensitive(
                value["campaign"]
            )
        )
    return out
