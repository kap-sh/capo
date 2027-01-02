"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ProfileOutboundRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.client_token
    import capo_connectcampaignsv2.types.event_trigger_context
    import capo_connectcampaignsv2.types.profile_id
    import capo_connectcampaignsv2.types.time_stamp


class ProfileOutboundRequest(TypedDict, closed=True):
    client_token: "capo_connectcampaignsv2.types.client_token.ClientToken"
    profile_id: "capo_connectcampaignsv2.types.profile_id.ProfileId"
    expiration_time: NotRequired["capo_connectcampaignsv2.types.time_stamp.TimeStamp"]
    event_trigger_context: NotRequired[
        "capo_connectcampaignsv2.types.event_trigger_context.EventTriggerContext"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileOutboundRequest) -> dict:
    out: dict = {}
    out["clientToken"] = value["client_token"]
    out["profileId"] = value["profile_id"]
    if "expiration_time" in value:
        import capo_connectcampaignsv2.types.time_stamp

        out["expirationTime"] = (
            capo_connectcampaignsv2.types.time_stamp._serialize_json(
                value["expiration_time"]
            )
        )
    if "event_trigger_context" in value:
        import capo_connectcampaignsv2.types.event_trigger_context

        out["eventTriggerContext"] = (
            capo_connectcampaignsv2.types.event_trigger_context._serialize_json(
                value["event_trigger_context"]
            )
        )
    return out
