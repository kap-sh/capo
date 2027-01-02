"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#OutboundRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.channel_subtype_parameters
    import capo_connectcampaignsv2.types.client_token
    import capo_connectcampaignsv2.types.time_stamp


class OutboundRequest(TypedDict, closed=True):
    client_token: "capo_connectcampaignsv2.types.client_token.ClientToken"
    expiration_time: "capo_connectcampaignsv2.types.time_stamp.TimeStamp"
    channel_subtype_parameters: "capo_connectcampaignsv2.types.channel_subtype_parameters.ChannelSubtypeParameters"


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundRequest) -> dict:
    out: dict = {}
    out["clientToken"] = value["client_token"]
    import capo_connectcampaignsv2.types.time_stamp

    out["expirationTime"] = capo_connectcampaignsv2.types.time_stamp._serialize_json(
        value["expiration_time"]
    )
    import capo_connectcampaignsv2.types.channel_subtype_parameters

    out["channelSubtypeParameters"] = (
        capo_connectcampaignsv2.types.channel_subtype_parameters._serialize_json(
            value["channel_subtype_parameters"]
        )
    )
    return out


def _redact_sensitive(value: OutboundRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_subtype_parameters" in value:
        import capo_connectcampaignsv2.types.channel_subtype_parameters

        out["channel_subtype_parameters"] = (
            capo_connectcampaignsv2.types.channel_subtype_parameters._redact_sensitive(
                value["channel_subtype_parameters"]
            )
        )
    return out
