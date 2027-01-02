"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#GetInstanceCommunicationLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_id


class GetInstanceCommunicationLimitsRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"


# --- restJson1 ser/de ---
def _serialize_json(value: GetInstanceCommunicationLimitsRequest) -> dict:
    out: dict = {}
    return out
