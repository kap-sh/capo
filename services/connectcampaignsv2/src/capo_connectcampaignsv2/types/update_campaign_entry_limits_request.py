"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignEntryLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.entry_limits_config


class UpdateCampaignEntryLimitsRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    entry_limits_config: (
        "capo_connectcampaignsv2.types.entry_limits_config.EntryLimitsConfig"
    )


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCampaignEntryLimitsRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.entry_limits_config

    out["entryLimitsConfig"] = (
        capo_connectcampaignsv2.types.entry_limits_config.serialize_json(
            value["entry_limits_config"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateCampaignEntryLimitsRequest:
    out: UpdateCampaignEntryLimitsRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("entryLimitsConfig") is not None:
        import capo_connectcampaignsv2.types.entry_limits_config

        out["entry_limits_config"] = (
            capo_connectcampaignsv2.types.entry_limits_config.deserialize_json(
                data["entryLimitsConfig"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateCampaignEntryLimitsRequest.entry_limits_config required"
        )
    return out
