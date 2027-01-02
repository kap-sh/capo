"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Certificates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.certificate

Certificates: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.certificate.Certificate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: Certificates) -> list:
    import capo_bedrock_agentcore_control.types.certificate

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.certificate._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> Certificates:
    import capo_bedrock_agentcore_control.types.certificate

    out: Certificates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.certificate._deserialize_json(item)
        )
    return out
