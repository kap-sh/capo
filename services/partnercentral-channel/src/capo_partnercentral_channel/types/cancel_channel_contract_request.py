"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CancelChannelContractRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.cancellation_reason
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_identifier
    import capo_partnercentral_channel.types.client_token


class CancelChannelContractRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier for the channel contract.</p>"""
    identifier: "capo_partnercentral_channel.types.channel_contract_identifier.ChannelContractIdentifier"
    """<p>The unique identifier of the channel contract to cancel.</p>"""
    reason: NotRequired[
        "capo_partnercentral_channel.types.cancellation_reason.CancellationReason"
    ]
    """<p>The reason for canceling the channel contract. Later requests don't change or remove it.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_channel.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelChannelContractRequest) -> dict:
    out: dict = {}
    out["catalog"] = value["catalog"]
    out["identifier"] = value["identifier"]
    if "reason" in value:
        out["reason"] = value["reason"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
