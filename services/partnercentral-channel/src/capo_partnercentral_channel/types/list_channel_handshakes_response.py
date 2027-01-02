"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelHandshakesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_handshake_summaries
    import capo_partnercentral_channel.types.next_token


class ListChannelHandshakesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_partnercentral_channel.types.channel_handshake_summaries.ChannelHandshakeSummaries"
    ]
    """<p>List of channel handshakes matching the criteria.</p>"""
    next_token: NotRequired["capo_partnercentral_channel.types.next_token.NextToken"]
    """<p>Token for retrieving the next page of results, if available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListChannelHandshakesResponse:
    out: ListChannelHandshakesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_partnercentral_channel.types.channel_handshake_summaries

        out["items"] = (
            capo_partnercentral_channel.types.channel_handshake_summaries._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
