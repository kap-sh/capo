"""Generated from Smithy shape ``com.amazonaws.bedrockagent#TrustedIdentitySources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.trusted_identity_source

TrustedIdentitySources: TypeAlias = list[
    "capo_bedrock_agent.types.trusted_identity_source.TrustedIdentitySource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TrustedIdentitySources) -> list:
    import capo_bedrock_agent.types.trusted_identity_source

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent.types.trusted_identity_source._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> TrustedIdentitySources:
    import capo_bedrock_agent.types.trusted_identity_source

    out: TrustedIdentitySources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.trusted_identity_source._deserialize_json(item)
        )
    return out
