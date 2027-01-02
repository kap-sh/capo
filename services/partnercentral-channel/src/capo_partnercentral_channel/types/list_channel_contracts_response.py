"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelContractsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_summaries
    import capo_partnercentral_channel.types.next_token


class ListChannelContractsResponse(TypedDict, closed=True):
    items: "capo_partnercentral_channel.types.channel_contract_summaries.ChannelContractSummaries"
    """<p>List of channel contracts matching the criteria.</p>"""
    next_token: NotRequired["capo_partnercentral_channel.types.next_token.NextToken"]
    """<p>Token for retrieving the next page of results, if available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListChannelContractsResponse:
    out: ListChannelContractsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_partnercentral_channel.types.channel_contract_summaries

        out["items"] = (
            capo_partnercentral_channel.types.channel_contract_summaries._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListChannelContractsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_partnercentral_channel.types.channel_contract_summaries

        out["items"] = (
            capo_partnercentral_channel.types.channel_contract_summaries._redact_sensitive(
                value["items"]
            )
        )
    return out
