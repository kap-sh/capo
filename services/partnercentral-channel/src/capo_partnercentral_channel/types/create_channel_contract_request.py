"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateChannelContractRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_payload
    import capo_partnercentral_channel.types.channel_contract_type
    import capo_partnercentral_channel.types.client_token
    import capo_partnercentral_channel.types.tag_list


class CreateChannelContractRequest(TypedDict, closed=True):
    contract_type: (
        "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType"
    )
    """<p>The type of channel contract to create (for example, managed services attestation).</p>"""
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier for the channel contract.</p>"""
    payload: "capo_partnercentral_channel.types.channel_contract_payload.ChannelContractPayload"
    """<p>The payload containing specific details for the contract type.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_channel.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    tags: NotRequired["capo_partnercentral_channel.types.tag_list.TagList"]
    """<p>Key-value pairs to associate with the channel contract.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateChannelContractRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_channel.types.channel_contract_type

    out["contractType"] = (
        capo_partnercentral_channel.types.channel_contract_type._serialize_aws_json_1_0(
            value["contract_type"]
        )
    )
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.channel_contract_payload

    out["payload"] = (
        capo_partnercentral_channel.types.channel_contract_payload._serialize_aws_json_1_0(
            value["payload"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_partnercentral_channel.types.tag_list

        out["tags"] = (
            capo_partnercentral_channel.types.tag_list._serialize_aws_json_1_0(
                value["tags"]
            )
        )
    return out


def _redact_sensitive(value: CreateChannelContractRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_partnercentral_channel.types.channel_contract_payload

        out["payload"] = (
            capo_partnercentral_channel.types.channel_contract_payload._redact_sensitive(
                value["payload"]
            )
        )
    return out
