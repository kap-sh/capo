"""Generated from Smithy shape ``com.amazonaws.bedrockagent#TrustedIdentitySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.identity_provider_arn
    import capo_bedrock_agent.types.identity_store_arn


class TrustedIdentitySourceIdentityStoreArnMember(TypedDict, closed=True):
    identityStoreArn: "capo_bedrock_agent.types.identity_store_arn.IdentityStoreArn"


class TrustedIdentitySourceIdentityProviderArnMember(TypedDict, closed=True):
    identityProviderArn: (
        "capo_bedrock_agent.types.identity_provider_arn.IdentityProviderArn"
    )


TrustedIdentitySource: TypeAlias = (
    TrustedIdentitySourceIdentityStoreArnMember
    | TrustedIdentitySourceIdentityProviderArnMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TrustedIdentitySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TrustedIdentitySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identityStoreArn" in value:
        return {"identityStoreArn": value["identityStoreArn"]}
    elif "identityProviderArn" in value:
        return {"identityProviderArn": value["identityProviderArn"]}
    else:
        raise SerializationError("TrustedIdentitySource: no variant present")


def _deserialize_json(data: dict) -> TrustedIdentitySource:
    if data.get("identityStoreArn") is not None:
        return {"identityStoreArn": data["identityStoreArn"]}
    elif data.get("identityProviderArn") is not None:
        return {"identityProviderArn": data["identityProviderArn"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TrustedIdentitySource: no recognized variant key")
