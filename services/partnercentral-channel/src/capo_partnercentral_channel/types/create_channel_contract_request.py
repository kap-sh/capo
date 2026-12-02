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
def serialize_aws_json_1_0(value: CreateChannelContractRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_channel.types.channel_contract_type

    out["contractType"] = (
        capo_partnercentral_channel.types.channel_contract_type.serialize_aws_json_1_0(
            value["contract_type"]
        )
    )
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.channel_contract_payload

    out["payload"] = (
        capo_partnercentral_channel.types.channel_contract_payload.serialize_aws_json_1_0(
            value["payload"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_partnercentral_channel.types.tag_list

        out["tags"] = capo_partnercentral_channel.types.tag_list.serialize_aws_json_1_0(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateChannelContractRequest:
    out: CreateChannelContractRequest = {}  # type: ignore[typeddict-item]
    if data.get("contractType") is not None:
        import capo_partnercentral_channel.types.channel_contract_type

        out["contract_type"] = (
            capo_partnercentral_channel.types.channel_contract_type.deserialize_aws_json_1_0(
                data["contractType"]
            )
        )
    else:
        import typing

        out["contract_type"] = typing.cast(
            "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
            "",
        )
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("payload") is not None:
        import capo_partnercentral_channel.types.channel_contract_payload

        out["payload"] = (
            capo_partnercentral_channel.types.channel_contract_payload.deserialize_aws_json_1_0(
                data["payload"]
            )
        )
    else:
        out["payload"] = {"$unknown": {"name": ""}}
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("tags") is not None:
        import capo_partnercentral_channel.types.tag_list

        out["tags"] = (
            capo_partnercentral_channel.types.tag_list.deserialize_aws_json_1_0(
                data["tags"]
            )
        )
    return out


def redact_sensitive(value: CreateChannelContractRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        import capo_partnercentral_channel.types.channel_contract_payload

        out["payload"] = (
            capo_partnercentral_channel.types.channel_contract_payload.redact_sensitive(
                value["payload"]
            )
        )
    return out
