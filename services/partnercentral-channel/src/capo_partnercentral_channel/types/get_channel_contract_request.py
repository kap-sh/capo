"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#GetChannelContractRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_identifier


class GetChannelContractRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier for the channel contract.</p>"""
    identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier"
    """<p>The unique identifier of the channel contract to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetChannelContractRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    out["identifier"] = value["identifier"]
    return out
