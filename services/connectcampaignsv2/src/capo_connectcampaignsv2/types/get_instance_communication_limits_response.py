"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#GetInstanceCommunicationLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.instance_communication_limits_config


class GetInstanceCommunicationLimitsResponse(TypedDict, closed=True):
    communication_limits_config: NotRequired[
        "capo_connectcampaignsv2.types.instance_communication_limits_config.InstanceCommunicationLimitsConfig"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInstanceCommunicationLimitsResponse:
    out: GetInstanceCommunicationLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("communicationLimitsConfig") is not None:
        import capo_connectcampaignsv2.types.instance_communication_limits_config

        out["communication_limits_config"] = (
            capo_connectcampaignsv2.types.instance_communication_limits_config._deserialize_json(
                data["communicationLimitsConfig"]
            )
        )
    return out
