"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#PutInstanceCommunicationLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_communication_limits_config
    import capo_connectcampaignsv2.types.instance_id


class PutInstanceCommunicationLimitsRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    communication_limits_config: "capo_connectcampaignsv2.types.instance_communication_limits_config.InstanceCommunicationLimitsConfig"


# --- restJson1 ser/de ---
def _serialize_json(value: PutInstanceCommunicationLimitsRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.instance_communication_limits_config

    out["communicationLimitsConfig"] = (
        capo_connectcampaignsv2.types.instance_communication_limits_config._serialize_json(
            value["communication_limits_config"]
        )
    )
    return out
