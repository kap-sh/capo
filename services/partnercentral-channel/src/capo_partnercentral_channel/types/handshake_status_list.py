"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#HandshakeStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.handshake_status

HandshakeStatusList: TypeAlias = list[
    "capo_partnercentral_channel.types.handshake_status.HandshakeStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HandshakeStatusList) -> list:
    import capo_partnercentral_channel.types.handshake_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_channel.types.handshake_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
