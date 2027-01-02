"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelHandshakePayload``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.revoke_service_period_payload
    import capo_partnercentral_channel.types.start_service_period_payload


class ChannelHandshakePayloadStartServicePeriodPayloadMember(TypedDict, closed=True):
    startServicePeriodPayload: "capo_partnercentral_channel.types.start_service_period_payload.StartServicePeriodPayload"


class ChannelHandshakePayloadRevokeServicePeriodPayloadMember(TypedDict, closed=True):
    revokeServicePeriodPayload: "capo_partnercentral_channel.types.revoke_service_period_payload.RevokeServicePeriodPayload"


ChannelHandshakePayload: TypeAlias = (
    ChannelHandshakePayloadStartServicePeriodPayloadMember
    | ChannelHandshakePayloadRevokeServicePeriodPayloadMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelHandshakePayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChannelHandshakePayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "startServicePeriodPayload" in value:
        import capo_partnercentral_channel.types.start_service_period_payload

        return {
            "startServicePeriodPayload": capo_partnercentral_channel.types.start_service_period_payload._serialize_aws_json_1_0(
                value["startServicePeriodPayload"]
            )
        }
    elif "revokeServicePeriodPayload" in value:
        import capo_partnercentral_channel.types.revoke_service_period_payload

        return {
            "revokeServicePeriodPayload": capo_partnercentral_channel.types.revoke_service_period_payload._serialize_aws_json_1_0(
                value["revokeServicePeriodPayload"]
            )
        }
    else:
        raise SerializationError("ChannelHandshakePayload: no variant present")
